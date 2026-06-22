# Source Generated with Decompyle++
# File: Reports_Logic/KREI/Logica_Reportes/__pycache__/KREI_ResultadosFinancieros.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from globalModulesShare.ContenedorVariables import Variables

class ResultadosFinancierosKREI(Variables):
    
    def __init__(self = None):
        super().__init__()
        pathEste = os.path.join(Variables().ruta_Trabajo, 'RFEKREI.xlsx')
        pathSur = os.path.join(Variables().ruta_Trabajo, 'RFSKREI.xlsx')
        self.columnas = [
            'Numarticulo',
            'idCliente',
            'NombreCte',
            'idClienteAsignatario',
            'NombreCteAsignatario',
            'NumCategoria',
            'Modelo',
            'Sucursal',
            'cantidad',
            'Venta',
            'NC_Bonif',
            'VentasNetas',
            'CostoTotal',
            'UtilidadBruta',
            'Compras',
            'VtasInternas',
            'NCreddeProv',
            'NCargodeProv',
            'ProvNCargoCargo',
            'ProvNCargoAbono',
            'ProvNCredCargo',
            'ProvNCredAbono',
            'NotaCargoCte',
            'Vendedor']
        if os.path.exists(pathEste):
            self.ReporteFinancieroKWESTE_KREI(pathEste)
            return None
        if None.path.exists(pathSur):
            self.ReporteFinancieroKWSUR_KREI(pathSur)
            return None

    
    def ReporteFinancieroKWESTE_KREI(self, PATH):
        df = pd.read_excel(PATH, 'Hoja2', **('sheet_name',))
        df.columns = df.columns.str.replace(' ', '_')
        pivot = pd.pivot_table(df, [
            'Numarticulo',
            'Modelo',
            'Sucursal',
            'idCliente',
            'NombreCte',
            'idClienteAsignatario',
            'NombreCteAsignatario',
            'NumCategoria',
            'Vendedor'], [
            'cantidad',
            'Venta',
            'NC_Bonif',
            'VentasNetas',
            'CostoTotal',
            'UtilidadBruta',
            '%_Margen_Conc',
            'Compras',
            'VtasInternas',
            'NCreddeProv',
            'NCargodeProv',
            'ProvNCargoCargo',
            'ProvNCargoAbono',
            'ProvNCredCargo',
            'ProvNCredAbono',
            'NotaCargoCte'], 'sum', **('index', 'values', 'aggfunc'))
        df_pivote = pivot.copy()
        df_pivote.reset_index(True, **('inplace',))
        df_unidades_facturadas = df_pivote.query('cantidad == 1').copy()
        df_unidades_facturadas_ordenado = df_unidades_facturadas[self.columnas]
        if len(df_unidades_facturadas_ordenado) == 0:
            return None
        None.insert(0, 'Concesionario', 'ESTE', True, **('loc', 'column', 'value', 'allow_duplicates'))
        departamento = None((lambda x = None: self.obtenerDepartamento(x)))
        df_unidades_facturadas_ordenado.insert(1, 'Departamento', departamento, False, **('loc', 'column', 'value', 'allow_duplicates'))
        col_numero_articulo = 'CH-' + df_unidades_facturadas_ordenado['Numarticulo'].map(str)
        col_modelo = 'AM' + df_unidades_facturadas_ordenado['Modelo'].map(str)
        df_unidades_facturadas_ordenado['Numarticulo'] = col_numero_articulo
        df_unidades_facturadas_ordenado['Modelo'] = col_modelo
        Margen = df_unidades_facturadas_ordenado['UtilidadBruta'] / df_unidades_facturadas_ordenado['VentasNetas']
        df_unidades_facturadas_ordenado.insert(16, 'Margen(%)', Margen, True, **('loc', 'column', 'value', 'allow_duplicates'))
        Fecha = Variables().date_movement_config_document()
        df_unidades_facturadas_ordenado.insert(26, 'Fecha', Fecha, True, **('loc', 'column', 'value', 'allow_duplicates'))
        for i in df_unidades_facturadas_ordenado:
            if 'fecha' in i.lower():
                
                try:
                    df_unidades_facturadas_ordenado[i] = pd.to_datetime(df_unidades_facturadas_ordenado[i], 'coerce', **('errors',))
                    df_unidades_facturadas_ordenado[i] = df_unidades_facturadas_ordenado[i].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    columnas_bol = df_unidades_facturadas_ordenado.select_dtypes(bool, **('include',)).columns.tolist()
                    df_unidades_facturadas_ordenado[columnas_bol] = df_unidades_facturadas_ordenado[columnas_bol].astype(str)
                    df_unidades_facturadas_ordenado.columns = df_unidades_facturadas_ordenado.columns.str.replace('_', ' ')
                    df_unidades_facturadas_ordenado.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_ResultadosFinancieros_KWESTE_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                    return None


    
    def ReporteFinancieroKWSUR_KREI(self, PATH):
        df = pd.read_excel(PATH, 'Hoja2', **('sheet_name',))
        df.columns = df.columns.str.replace(' ', '_')
        pivot = pd.pivot_table(df, [
            'Numarticulo',
            'Modelo',
            'Sucursal',
            'idCliente',
            'NombreCte',
            'idClienteAsignatario',
            'NombreCteAsignatario',
            'NumCategoria',
            'Vendedor'], [
            'cantidad',
            'Venta',
            'NC_Bonif',
            'VentasNetas',
            'CostoTotal',
            'UtilidadBruta',
            '%_Margen_Conc',
            'Compras',
            'VtasInternas',
            'NCreddeProv',
            'NCargodeProv',
            'ProvNCargoCargo',
            'ProvNCargoAbono',
            'ProvNCredCargo',
            'ProvNCredAbono',
            'NotaCargoCte'], 'sum', **('index', 'values', 'aggfunc'))
        df_pivote = pivot.copy()
        df_pivote.reset_index(True, **('inplace',))
        df_unidades_facturadas = df_pivote.query('cantidad == 1').copy()
        df_unidades_facturadas_ordenado = df_unidades_facturadas[self.columnas]
        if len(df_unidades_facturadas_ordenado) == 0:
            return None
        None.insert(0, 'Concesionario', 'SUR', True, **('loc', 'column', 'value', 'allow_duplicates'))
        departamento = None((lambda x = None: self.obtenerDepartamento(x)))
        df_unidades_facturadas_ordenado.insert(1, 'Departamento', departamento, False, **('loc', 'column', 'value', 'allow_duplicates'))
        col_numero_articulo = 'CH-' + df_unidades_facturadas_ordenado['Numarticulo'].map(str)
        col_modelo = 'AM' + df_unidades_facturadas_ordenado['Modelo'].map(str)
        df_unidades_facturadas_ordenado['Numarticulo'] = col_numero_articulo
        df_unidades_facturadas_ordenado['Modelo'] = col_modelo
        Margen = df_unidades_facturadas_ordenado['UtilidadBruta'] / df_unidades_facturadas_ordenado['VentasNetas']
        df_unidades_facturadas_ordenado.insert(16, 'Margen(%)', Margen, True, **('loc', 'column', 'value', 'allow_duplicates'))
        Fecha = Variables().date_movement_config_document()
        df_unidades_facturadas_ordenado.insert(26, 'Fecha', Fecha, True, **('loc', 'column', 'value', 'allow_duplicates'))
        for i in df_unidades_facturadas_ordenado:
            if 'fecha' in i.lower():
                
                try:
                    df_unidades_facturadas_ordenado[i] = pd.to_datetime(df_unidades_facturadas_ordenado[i], 'coerce', **('errors',))
                    df_unidades_facturadas_ordenado[i] = df_unidades_facturadas_ordenado[i].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    columnas_bol = df_unidades_facturadas_ordenado.select_dtypes(bool, **('include',)).columns.tolist()
                    df_unidades_facturadas_ordenado[columnas_bol] = df_unidades_facturadas_ordenado[columnas_bol].astype(str)
                    df_unidades_facturadas_ordenado.columns = df_unidades_facturadas_ordenado.columns.str.replace('_', ' ')
                    df_unidades_facturadas_ordenado.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_ResultadosFinancieros_KWSUR_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                    return None


    
    def obtenerDepartamento(self, valor):
        currentYear = Variables().fecha_hoy.year
        if valor < currentYear:
            return 'SEMINUEVAS'

    __classcell__ = None

