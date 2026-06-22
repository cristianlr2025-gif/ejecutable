# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/SalidasEnVale.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from Variables.ContenedorVariables import Variables

class SalidasEnVale(Variables):
    
    def __init__(self = None):
        super().__init__()
        self.nombre_doc = 'SVS.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df_Sin_Requisiciones = df.query("Tipo != ['Requisiciones']").copy()
        df_format1 = df_Sin_Requisiciones[df_Sin_Requisiciones.columns[0:52]].copy()
        for column_title in df_format1:
            if 'Fecha' in column_title:
                
                try:
                    df_format1[column_title] = df_format1[column_title].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    columnas_bol = df_format1.select_dtypes(bool, **('include',)).columns.tolist()
                    df_format1[columnas_bol] = df_format1[columnas_bol].astype(str)
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                        df_format1.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                        return None
                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                    return None


    __classcell__ = None

