# Source Generated with Decompyle++
# File: Reports_Logic/KREI/Logica_Reportes/__pycache__/KREI_CreditoKW.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from globalModulesShare.ContenedorVariables import Variables

class CreditoKWESTEKREI(Variables):
    
    def CreditoKWESTE_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'CEKREI.xlsx')
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df2 = df[df.columns[0:52]].copy()
        df2 = df2.replace(';', '_', True, **('to_replace', 'value', 'regex'))
        df2.insert(0, 'Concesionario', 'KW ESTE', False, **('allow_duplicates',))
        for i in df2:
            if 'fecha' in i.lower():
                
                try:
                    df2[i] = pd.to_datetime(df2[i], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    for i in df2:
                        if 'fecha' in i.lower():
                            
                            try:
                                df2[i] = df2[i].dt.strftime('%d/%m/%Y')
                            finally:
                                continue
                                continue
                                continue
                                df2['Mes'] = Variables().nombre_mes_actual_abreviado()
                                columnas_bol = df2.select_dtypes(bool, **('include',)).columns.tolist()
                                df2[columnas_bol] = df2[columnas_bol].astype(str)
                                df2.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_Credito_KWESTE_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                                return None



    
    def CreditoKWSUR_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'CSKREI.xlsx')
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df2 = df[df.columns[0:52]].copy()
        df2 = df2.replace(';', '_', True, **('to_replace', 'value', 'regex'))
        df2.insert(0, 'Concesionario', 'KW SUR', False, **('allow_duplicates',))
        for i in df2:
            if 'fecha' in i.lower():
                
                try:
                    df2[i] = pd.to_datetime(df2[i], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    for i in df2:
                        if 'fecha' in i.lower():
                            
                            try:
                                df2[i] = df2[i].dt.strftime('%d/%m/%Y')
                            finally:
                                continue
                                continue
                                continue
                                df2['Mes'] = Variables().nombre_mes_actual_abreviado()
                                columnas_bol = df2.select_dtypes(bool, **('include',)).columns.tolist()
                                df2[columnas_bol] = df2[columnas_bol].astype(str)
                                df2.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_Credito_KWSUR_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                                return None




