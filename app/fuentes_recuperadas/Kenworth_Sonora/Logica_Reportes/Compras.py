# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/Compras.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from Variables.ContenedorVariables import Variables

class Compras(Variables):
    
    def __init__(self = None):
        super().__init__()
        self.nombre_doc = 'CDS.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df2 = df.copy()
        df2.rename({
            'Fecha Docto.': 'FD',
            'Fecha Captura': 'FC' }, True, **('columns', 'inplace'))
        df2.insert(5, 'Hoy', Variables().date_movement_config_document(), False, **('loc', 'column', 'value', 'allow_duplicates'))
        df2['FD'] = pd.to_datetime(df2.FD, '%d/%m/%Y', **('format',))
        df2['FC'] = pd.to_datetime(df2.FC, '%d/%m/%Y', **('format',))
        df2['Hoy'] = pd.to_datetime(df2.Hoy, '%d/%m/%Y', **('format',))
        df2.insert(6, 'Antigüedad', df2['FC'] - df2['FD'], False, **('loc', 'column', 'value', 'allow_duplicates'))
        df2.insert(7, 'Antigüedad Fact', df2['Hoy'] - df2['FD'], False, **('loc', 'column', 'value', 'allow_duplicates'))
        df2['Antigüedad'] = pd.to_numeric(df2['Antigüedad'].dt.days, 'integer', **('downcast',))
        df2['Antigüedad Fact'] = pd.to_numeric(df2['Antigüedad Fact'].dt.days, 'integer', **('downcast',))
        for column in df2['Antigüedad']:
            if column < 0:
                df2['Antigüedad'] = df2['Antigüedad'].replace(column, 0)
                continue
        df2['Mes'] = df2['FD'].apply((lambda x: Variables().nombre_mes_base_columna_month_year(x)))
        df2.rename({
            'FD': 'Fecha Docto.',
            'FC': 'Fecha Captura' }, True, **('columns', 'inplace'))
        df2.drop([
            'Folio',
            'Hoy'], 1, True, **('axis', 'inplace'))
        columnas_bol = df2.select_dtypes(bool, **('include',)).columns.tolist()
        df2[columnas_bol] = df2[columnas_bol].astype(str)
        self.columnas_fecha = df2.select_dtypes([
            'datetime64'], **('include',)).columns
        for column_title in self.columnas_fecha:
            
            try:
                df2[column_title] = df2[column_title].dt.strftime('%d/%m/%Y')
            finally:
                continue
                continue
                if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                    df2.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                    return None
                None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                return None


    __classcell__ = None

