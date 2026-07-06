# ============================================================================
# Resultados Financieros - Kenworth Sonora
# Reconstruido FIEL a la version actual (bytecode 3.11) del reporte.
# MODIFICACION: se agrega la columna 'TipoUnidad' como ULTIMA columna.
#
# Si algo falla, NO cierra la app: escribe el detalle en
# 'ERROR_ResultadosFinancieros.txt' dentro de la carpeta de trabajo de Sonora.
# ============================================================================
import os
import traceback

import pandas as pd

from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios


class ResultadosFinancieros(Variables):

    def __init__(self):
        super().__init__()
        self.concesionario = Concesionarios().concesionarioSonora  # "KWSON"
        self.variables = Variables()
        self.nombre_doc = 'RFS.xlsx'
        try:
            self._procesar()
        except Exception:
            self._registrar_error(traceback.format_exc())

    def _registrar_error(self, detalle):
        try:
            ruta_log = os.path.join(self.variables.ruta_Trabajos_kwsonora, 'ERROR_ResultadosFinancieros.txt')
        except Exception:
            ruta_log = os.path.join(os.path.expanduser('~'), 'ERROR_ResultadosFinancieros.txt')
        try:
            with open(ruta_log, 'w', encoding='utf-8') as f:
                f.write(detalle)
        except Exception:
            pass
        print(detalle)

    def obtenerDepartamento(self, valor):
        if str(valor).lower() == 'usado':
            return 'VENTA DE UNIDADES USADAS'
        return 'VENTA DE UNIDADES NUEVAS'

    def _columna_tipo_unidad(self, df):
        # Encuentra la columna TipoUnidad sin importar mayusculas/espacios/guiones.
        for c in df.columns:
            if str(c).lower().replace('_', '').replace(' ', '') == 'tipounidad':
                return c
        return None

    def _procesar(self):
        columnas = [
            'Departamento', 'Numarticulo', 'Sucursal', 'Modelo', 'idCliente', 'NombreCte',
            'idClienteAsignatario', 'NombreCteAsignatario', 'Vendedor', 'NumCategoria', 'cantidad',
            'Venta', 'NC_Bonif', 'VentasNetas', 'CostoTotal', 'UtilidadBruta', 'Margen(%)', 'Compras',
            'VtasInternas', 'NCreddeProv', 'NCargodeProv', 'ProvNCargoCargo', 'ProvNCargoAbono',
            'ProvNCredCargo', 'ProvNCredAbono', 'NotaCargoCte', 'InteresesPP', 'Fecha', 'Mes', 'Ciudad', 'Estado']

        path = os.path.join(self.variables.ruta_Trabajos_kwsonora, self.nombre_doc)
        df = pd.read_excel(path, sheet_name='Hoja2')
        df = df.replace(to_replace=';', value='-', regex=True)
        df.columns = df.columns.str.replace(' ', '_')

        # Mapa TipoUnidad por Numarticulo (del archivo original, antes de los prefijos).
        col_tu = self._columna_tipo_unidad(df)
        mapa_tipo_unidad = None
        if col_tu is not None:
            base_tu = df[['Numarticulo', col_tu]].copy()
            base_tu['Numarticulo'] = base_tu['Numarticulo'].astype(str)
            mapa_tipo_unidad = base_tu.drop_duplicates(subset='Numarticulo').set_index('Numarticulo')[col_tu]

        df_funcional = df[df['cantidad'] == 1].shape[0]
        if df_funcional <= 0:
            return

        pivot = pd.pivot_table(
            df,
            index=['Numarticulo', 'Modelo', 'Sucursal', 'idCliente', 'NombreCte',
                   'idClienteAsignatario', 'NombreCteAsignatario', 'NumCategoria'],
            values=['cantidad', 'Venta', 'NC_Bonif', 'VentasNetas', 'CostoTotal', 'UtilidadBruta',
                    'Compras', 'VtasInternas', 'NCreddeProv', 'NCargodeProv', 'ProvNCargoCargo',
                    'ProvNCargoAbono', 'ProvNCredCargo', 'ProvNCredAbono', 'NotaCargoCte',
                    'CondicionUnidad', 'NomDepto', 'Vendedor', 'InteresesPP'],
            aggfunc='sum')
        pivot.reset_index(inplace=True)
        pivot = pivot.query('cantidad != 0')

        # Elimina los articulos que tengan alguna cantidad negativa
        numarticulos_con_cantidades_negativas = pivot[pivot['cantidad'] < 0]['Numarticulo'].unique()
        pivot = pivot[~pivot['Numarticulo'].isin(numarticulos_con_cantidades_negativas)]

        if len(pivot) == 0:
            self.variables.guardar_datos_dataframe(self.nombre_doc, pivot, self.concesionario)
            return

        pivot.insert(loc=15, column='Margen(%)', value=pivot['UtilidadBruta'] / pivot['VentasNetas'], allow_duplicates=True)

        departamento = pivot['CondicionUnidad'].apply(lambda x: self.obtenerDepartamento(x))
        pivot.insert(loc=0, column='Departamento', value=departamento, allow_duplicates=False)

        col_numero_articulo = 'CH-' + pivot['Numarticulo'].map(str)
        col_modelo = 'AM-' + pivot['Modelo'].map(str)
        pivot['Numarticulo'] = col_numero_articulo
        pivot['Modelo'] = col_modelo

        pivot['Fecha'] = self.variables.date_movement_config_document().replace(day=1)
        pivot['Mes'] = self.variables.nombre_mes_actual_abreviado()
        pivot['Ciudad'] = 'Pendiente'
        pivot['Estado'] = 'Pendiente'

        for column_name in pivot.columns:
            if 'fecha' in column_name.lower():
                pivot = self.variables.global_date_format_america(pivot, column_name)
                pivot = self.variables.global_date_format_dmy_mexican(pivot, column_name)

        columnas_bol = pivot.select_dtypes(include=bool).columns.tolist()
        pivot[columnas_bol] = pivot[columnas_bol].astype(str)

        pivot.drop(['CondicionUnidad'], axis=1, inplace=True)
        pivot = pivot[columnas]

        # === CONSERVAR 'TipoUnidad' COMO ULTIMA COLUMNA ===
        # Numarticulo viene con prefijo 'CH-'; se quita para mapear contra el archivo original.
        if mapa_tipo_unidad is not None:
            pivot['TipoUnidad'] = pivot['Numarticulo'].astype(str).str.replace(r'^CH-', '', regex=True).map(mapa_tipo_unidad)

        self.variables.guardar_datos_dataframe(self.nombre_doc, pivot, self.concesionario)
