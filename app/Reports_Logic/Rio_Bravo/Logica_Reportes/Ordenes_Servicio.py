# ============================================================================
# Ordenes de Servicio - Rio Bravo
# Reconstruido desde bytecode (.pyc) y limpiado a Python valido.
# MODIFICACION: se agregan dos columnas al final del reporte:
#   - 'Fecha Movimiento'  = valor del input de Fecha Movimiento
#                           (Variables().date_movement_config_document())
#   - 'Cantidad_Trabajos' = 1 para todas las filas
#
# Ademas: si algo falla durante el proceso, NO cierra la app; escribe el
# detalle del error en 'ERROR_OrdenesServicio.txt' dentro de la carpeta de
# trabajo (la misma donde esta OSR.xlsx) para poder diagnosticarlo.
# ============================================================================
import os
import traceback

import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios


class OrdenesServicio(Variables):

    def __init__(self):
        self.nombre_doc = 'OSR.xlsx'
        self.nombre_doc1 = 'OSR1.xlsx'
        self.concesionario = Concesionarios().concesionarioRioBravo  # "KWRB"
        try:
            self._procesar()
        except Exception:
            self._registrar_error(traceback.format_exc())

    def _registrar_error(self, detalle):
        try:
            ruta_log = os.path.join(Variables().ruta_Trabajos_kwrb, 'ERROR_OrdenesServicio.txt')
        except Exception:
            ruta_log = os.path.join(os.path.expanduser('~'), 'ERROR_OrdenesServicio.txt')
        try:
            with open(ruta_log, 'w', encoding='utf-8') as f:
                f.write(detalle)
        except Exception:
            pass
        print(detalle)

    def _fecha_movimiento(self):
        # Valor del input de Fecha Movimiento; si no esta configurado, no truena.
        try:
            return Variables().date_movement_config_document()
        except Exception:
            return ''

    def _procesar(self):
        exceptoKenworth = ['KENWORTH MEXICANA', 'KENWORTH DEL ESTE']
        registroos_tallerMovil = ['TM', 'Taller Movil']
        registroos_exceptoTipoServicio = ['Rescate Avalado', 'Rescate Carretero', 'TM', 'Taller Movil']
        registros_excluir = ['KENWORTH', 'PACCAR PARTS MEXICO', 'ALESSO', 'PACCAR FINANCIAL MEXICO', 'PACLEASE MEXICANA']

        path = os.path.join(Variables().ruta_Trabajos_kwrb, self.nombre_doc)
        try:
            df = pd.read_excel(path, sheet_name='Hoja2')
        except Exception:
            df = pd.read_excel(path, sheet_name=0)
        df = df.replace(to_replace=';', value='-', regex=True)

        df1 = df.copy()
        df1 = df1.rename(columns={'Número Orden': 'num', 'Unidad': 'UNI'})
        df1.insert(loc=0, column='OS', value='OS', allow_duplicates=False)
        df1.insert(loc=2, column='Num Orden', value=df1['OS'].map(str) + '' + df1['num'].map(str), allow_duplicates=False)
        df1.insert(loc=3, column='UN', value='UN-', allow_duplicates=False)
        df1.insert(loc=5, column='Unidad', value=df1['UN'].map(str) + '' + df1['UNI'].map(str), allow_duplicates=True)
        df1.drop(['OS', 'num', 'UN', 'UNI'], axis=1, inplace=True)
        df1.insert(loc=5, column='Clasificacion Cliente', value='CLIENTES GENERALES', allow_duplicates=False)

        # --- Clasificacion por cliente ---
        kenworths_concesionarios = df1.query(
            "Cliente.str.contains('KENWORTH') and not Cliente.str.contains('|'.join(@exceptoKenworth))",
            local_dict={'exceptoKenworth': exceptoKenworth}).copy()
        kenworths_concesionarios['Clasificacion Cliente'] = 'CONCESIONARIOS'

        garantia = df1.query("Cliente == ['KENWORTH MEXICANA', 'ALESSO', 'PACCAR PARTS MEXICO']").copy()
        garantia['Clasificacion Cliente'] = 'GARANTIA'

        plm = df1.query("Cliente == ['PACCAR FINANCIAL MEXICO', 'PACLEASE MEXICANA']").copy()
        plm['Clasificacion Cliente'] = 'PLM'

        ci = df1.query("Cliente == ['KENWORTH DEL ESTE']").copy()
        ci['Clasificacion Cliente'] = 'CI'

        clientesGenerales = df1.query(
            "~Cliente.str.contains('|'.join(@registros_excluir))",
            local_dict={'registros_excluir': registros_excluir}).copy()
        clientesGenerales['Clasificacion Cliente'] = 'CLIENTES GENERALES'

        df_clasificado_cliente = pd.concat(
            [kenworths_concesionarios, garantia, plm, ci, clientesGenerales], join='inner').copy()
        df_clasificado_cliente = df_clasificado_cliente.rename(
            columns={'Clasificacion Cliente': 'CL', 'Tipo Servicio': 'Tipop'})

        # --- Sub-clasificacion por tipo de servicio ---
        df_exceptoGarantia = df_clasificado_cliente.query("CL != ['GARANTIA']")
        df_soloGarantia = df_clasificado_cliente.query("CL == ['GARANTIA']")

        df_rescateAvalado = df_exceptoGarantia.query("Tipop == ['Rescate Avalado']").copy()
        df_rescateAvalado['CL'] = 'RESCATES AVALADOS'

        df_rescateCarretero = df_exceptoGarantia.query("Tipop == ['Rescate Carretero']").copy()
        df_rescateCarretero['CL'] = 'RESCATES CARRETEROS'

        df_tallerMovil = df_exceptoGarantia.query(
            "Tipop.str.contains('|'.join(@registroos_tallerMovil))",
            local_dict={'registroos_tallerMovil': registroos_tallerMovil}).copy()
        df_tallerMovil['CL'] = 'TALLER MOVIL'

        df_noClasificadosTipoServicio = df_exceptoGarantia.query(
            "~Tipop.str.contains('|'.join(@registroos_exceptoTipoServicio))",
            local_dict={'registroos_exceptoTipoServicio': registroos_exceptoTipoServicio})

        df_clasificadoPorTiposervicio = pd.concat(
            [df_soloGarantia, df_rescateAvalado, df_rescateCarretero, df_tallerMovil, df_noClasificadosTipoServicio],
            join='inner')
        df_clasificadoPorTiposervicio.insert(6, 'Clasificacion Venta', df_clasificadoPorTiposervicio['CL'], allow_duplicates=False)

        columna = df_clasificadoPorTiposervicio.pop('Subtotal Ref Sin Facturar')
        df_clasificadoPorTiposervicio.insert(21, 'Subtotal Ref Sin Facturar', columna)

        total_os_pde_fact = df[['MO', 'CM', 'TOT', 'Subtotal Ref Sin Facturar']].sum(axis=1)
        df_clasificadoPorTiposervicio.insert(loc=25, column='Total OS Pde Fact', value=total_os_pde_fact, allow_duplicates=False)
        df_clasificadoPorTiposervicio['Total OS Pde Fact'] = df_clasificadoPorTiposervicio['Total OS Pde Fact'].apply(lambda x: '{:.2f}'.format(x))
        df_clasificadoPorTiposervicio['Total OS Pde Fact'] = df_clasificadoPorTiposervicio['Total OS Pde Fact'].astype(float).fillna(0)

        df_clasificadoPorTiposervicio = df_clasificadoPorTiposervicio.rename(
            columns={'CL': 'Clasificacion Cliente', 'Tipop': 'Tipo Servicio'})

        # --- Formato de fechas dd/mm/YYYY ---
        for column_title in df_clasificadoPorTiposervicio:
            if 'Fecha' in column_title:
                try:
                    df_clasificadoPorTiposervicio[column_title] = df_clasificadoPorTiposervicio[column_title].dt.strftime('%d/%m/%Y')
                except Exception:
                    continue

        columnas_bol = df_clasificadoPorTiposervicio.select_dtypes(include=bool).columns.tolist()
        df_clasificadoPorTiposervicio[columnas_bol] = df_clasificadoPorTiposervicio[columnas_bol].astype(str)

        # NOTA: se elimino el recorte 'iloc[:, :Estado Orden Global]' del codigo
        # viejo porque borraba columnas posteriores (entre ellas 'id').
        # Ahora se conservan TODAS las columnas.

        # === NUEVAS COLUMNAS ===
        df_clasificadoPorTiposervicio['Fecha Movimiento'] = self._fecha_movimiento()
        df_clasificadoPorTiposervicio['Cantidad_Trabajos'] = 1

        # --- Guardado con el helper actual (maneja CSV/Excel y rutas destino) ---
        Variables().guardar_datos_dataframe(self.nombre_doc, df_clasificadoPorTiposervicio, self.concesionario)
