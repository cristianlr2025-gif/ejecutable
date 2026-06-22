# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/Credito.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from globalModulesShare.ContenedorVariables import Variables

class Credito(Variables):
    
    def __init__(self):
        self.nombre_doc = 'CR.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df2 = df[df.columns[0:52]].copy()
        df2.insert(2, 'Clasificacion', 'CLIENTES GENERALES', False, **('loc', 'column', 'value', 'allow_duplicates'))
        n = df2[df2.Cliente.str.contains('KENWORTH')]
        concesionarios = n[n['Cliente'] != 'KENWORTH MEXICANA'].copy()
        concesionarios['Clasificacion'] = concesionarios['Clasificacion'].replace('CLIENTES GENERALES', 'CONCESIONARIOS')
        kenmex = df2[df2['Cliente'] == 'KENWORTH MEXICANA'].copy()
        kenmex['Clasificacion'] = kenmex['Clasificacion'].replace('CLIENTES GENERALES', 'KENMEX')
        paccarp = df2[df2['Cliente'] == 'PACCAR PARTS MEXICO'].copy()
        paccarp['Clasificacion'] = paccarp['Clasificacion'].replace('CLIENTES GENERALES', 'PACCAR PARTS')
        array_plm = [
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA']
        plm = df2[df2.Cliente.str.contains('|'.join(array_plm))].copy()
        plm['Clasificacion'] = plm['Clasificacion'].replace('CLIENTES GENERALES', 'PLM')
        alesso = df2[df2['Cliente'] == 'ALESSO'].copy()
        alesso['Clasificacion'] = alesso['Clasificacion'].replace('CLIENTES GENERALES', 'ALESSO')
        arr_clientes_nogene = [
            'KENWORTH',
            'PACCAR PARTS MEXICO',
            'ALESSO',
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA']
        clientesg = df2[~df2.Cliente.str.contains('|'.join(arr_clientes_nogene))].copy()
        df_complete = pd.concat([
            concesionarios,
            kenmex,
            paccarp,
            plm,
            alesso,
            clientesg], 'inner', **('join',)).copy()
        for column_title in df_complete:
            if 'Fecha' in column_title:
                
                try:
                    df_complete[column_title] = df_complete[column_title].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    columnas_bol = df_complete.select_dtypes(bool, **('include',)).columns.tolist()
                    df_complete[columnas_bol] = df_complete[columnas_bol].astype(str)
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                        df_complete.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                    else:
                        df_complete.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                    self.nombre_doc2 = 'CRG.xlsx'
                    CreditoGlobal = df_complete.copy()
                    CreditoGlobal.drop([
                        'Clasificacion'], 1, True, **('axis', 'inplace'))
                    CreditoGlobal['Mes'] = Variables().nombre_mes_actual_abreviado()
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc2)).split('.')[1] == self.nombre_doc2.split('.')[1]:
                        CreditoGlobal.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc2), False, **('index',))
                        return None
                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc2), 'utf-8', False, **('encoding', 'index'))
                    return None



