# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/BackOrder.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
import numpy as np
from Variables.ContenedorVariables import Variables

class BackOrder(Variables):
    
    def __init__(self = None):
        super().__init__()
        self.nombre_doc = 'BOS.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df2 = df.copy()
        df2.columns = df2.columns.str.replace(' ', '_')
        df2 = df2.rename({
            'Número_BO': 'num' }, **('columns',))
        df2.insert(2, 'Número_BO', 'BO' + df2['num'].map(str), True, **('loc', 'column', 'value', 'allow_duplicates'))
        df2['FechaHoy'] = Variables().date_movement_config_document()
        self.columnas_fecha = df2.select_dtypes([
            'datetime64'], **('include',)).columns
        for column_title in self.columnas_fecha:
            
            try:
                df2[column_title] = pd.to_datetime(df2[column_title], 'coerce', **('errors',))
            finally:
                continue
                continue
                df_no_nat = df2.query("Fecha_Alta_FC != ['NaT']").copy()
                df_no_nat['Antigüedad'] = df_no_nat['FechaHoy'] - df_no_nat['Fecha_Alta_FC']
                df_nat = df2.query("Fecha_Alta_FC == ['NaT']").copy()
                df_nat['Antigüedad'] = df_nat['FechaHoy'] - df_nat['Fecha_Alta']
                df_resta_fechas = pd.concat([
                    df_no_nat,
                    df_nat], 'inner', **('join',))
                df_resta_fechas.drop([
                    'Folio',
                    'FechaHoy',
                    'Unidad_Relacionada',
                    'num'], 1, True, **('axis', 'inplace'))
                for column_title in self.columnas_fecha:
                    
                    try:
                        df_resta_fechas[column_title] = df_resta_fechas[column_title].dt.strftime('%d/%m/%Y')
                    finally:
                        continue
                        continue
                        columnas_bol = df_resta_fechas.select_dtypes(bool, **('include',)).columns.tolist()
                        df_resta_fechas[columnas_bol] = df_resta_fechas[columnas_bol].astype(str)
                        df_resta_fechas['Antigüedad'] = pd.to_numeric(df_resta_fechas['Antigüedad'].dt.days, 'integer', **('downcast',))
                        for column in df_resta_fechas['Antigüedad']:
                            if column < 0:
                                df_resta_fechas['Antigüedad'] = df_resta_fechas['Antigüedad'].replace(column, 0)
                                continue
                        df_resta_fechas.columns = df_resta_fechas.columns.str.replace('_', ' ')
                        if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                            df_resta_fechas.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                            return None
                        None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                        return None



    __classcell__ = None

