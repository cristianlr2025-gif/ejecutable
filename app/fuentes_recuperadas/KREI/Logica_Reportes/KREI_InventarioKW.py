# Source Generated with Decompyle++
# File: Reports_Logic/KREI/Logica_Reportes/__pycache__/KREI_InventarioKW.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from globalModulesShare.ContenedorVariables import Variables

class InventarioKWESTEKREI(Variables):
    
    def InventarioKWESTE_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'ICEKREI.xlsx')
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df2 = df[df.columns[0:33]].copy()
        df2.insert(0, 'Concesionario', 'KW ESTE', False, **('allow_duplicates',))
        for column_title in df2:
            if 'Fecha' in column_title:
                
                try:
                    df2[column_title] = pd.to_datetime(df2[column_title], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    for i in df2:
                        
                        try:
                            if 'Fecha' in i:
                                df2[i] = df2[i].dt.strftime('%d/%m/%Y')
                        finally:
                            continue
                            continue
                            df2['Mes'] = Variables().nombre_mes_actual_abreviado()
                            columnas_bol = df2.select_dtypes(bool, **('include',)).columns.tolist()
                            df2[columnas_bol] = df2[columnas_bol].astype(str)
                            df2.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_InventarioCosteado_KWESTE_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                            return None



    
    def InventarioKWSUR_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'ICSKREI.xlsx')
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df2 = df[df.columns[0:33]].copy()
        df2.insert(0, 'Concesionario', 'KW SUR', False, **('allow_duplicates',))
        for column_title in df2:
            if 'Fecha' in column_title:
                
                try:
                    df2[column_title] = pd.to_datetime(df2[column_title], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    for i in df2:
                        
                        try:
                            if 'Fecha' in i:
                                df2[i] = df2[i].dt.strftime('%d/%m/%Y')
                        finally:
                            continue
                            continue
                            df2['Mes'] = Variables().nombre_mes_actual_abreviado()
                            columnas_bol = df2.select_dtypes(bool, **('include',)).columns.tolist()
                            df2[columnas_bol] = df2[columnas_bol].astype(str)
                            df2.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_InventarioCosteado_KWSUR_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                            return None




