# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/ResultadosFinancieros.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from Variables.ContenedorVariables import Variables

class ResultadosFinancieros(Variables):
    
    def __init__(self = None):
        super().__init__()
        columnas = [
            'Sucursal',
            'Numarticulo',
            'idCliente',
            'NombreCte',
            'idClienteAsignatario',
            'NombreCteAsignatario',
            'Vendedor',
            'NumCategoria',
            'Modelo',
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
            'NotaCargoCte']
        self.nombre_doc = 'RFS.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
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
        df_unidades_facturadas_ordenado = df_unidades_facturadas[columnas]
        if len(df_unidades_facturadas_ordenado) == 0:
            Variables().guardar_datos_dataframe(self.nombre_doc, df_unidades_facturadas_ordenado)
            return None
        None.insert(1, 'ZonaVenta', df_unidades_facturadas_ordenado['Sucursal'], True, **('loc', 'column', 'value', 'allow_duplicates'))
        df_unidades_facturadas_ordenado.insert(16, 'Margen(%)', df_unidades_facturadas_ordenado['UtilidadBruta'] / df_unidades_facturadas_ordenado['VentasNetas'], True, **('loc', 'column', 'value', 'allow_duplicates'))
        departamento = None((lambda x = None: self.obtenerDepartamento(x)))
        df_unidades_facturadas_ordenado.insert(0, 'Departamento', departamento, False, **('loc', 'column', 'value', 'allow_duplicates'))
        col_numero_articulo = df_unidades_facturadas_ordenado['Numarticulo'].map(str)
        col_modelo = df_unidades_facturadas_ordenado['Modelo'].map(str)
        df_unidades_facturadas_ordenado['Numarticulo'] = col_numero_articulo
        df_unidades_facturadas_ordenado['Modelo'] = col_modelo
        df_unidades_facturadas_ordenado['Fecha'] = Variables().date_movement_config_document().replace(1, **('day',))
        df_unidades_facturadas_ordenado['Ciudad'] = 'Pendiente'
        df_unidades_facturadas_ordenado['Estado'] = 'Pendiente'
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
                    Variables().guardar_datos_dataframe(self.nombre_doc, df_unidades_facturadas_ordenado)
                    return None


    
    def obtenerDepartamento(self, valor):
        currentYear = datetime.now().year
        if valor < currentYear:
            return 'Unidades Seminuevas'

    __classcell__ = None

