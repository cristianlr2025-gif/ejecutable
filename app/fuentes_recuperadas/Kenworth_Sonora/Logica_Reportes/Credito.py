# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/Credito.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from Variables.ContenedorVariables import Variables

class Credito(Variables):
    
    def __init__(self = None):
        super().__init__()
        self.nombre_doc = 'CS.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df2 = df[df.columns[0:52]].copy()
        df2 = df2.replace(';', '_', True, **('to_replace', 'value', 'regex'))
        df2.columns = df2.columns.str.replace(' ', '_')
        df2.insert(2, 'Clasificacion', 'CLIENTES GENERALES', False, **('loc', 'column', 'value', 'allow_duplicates'))
        array_excepto_clientes = [
            'KENWORTH',
            'PACCAR PARTS MEXICO',
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA',
            'DISTRIBUIDORA MEGAMAK',
            'SEGUROS',
            'SEGURO',
            'GRUPO NACIONAL PROVINCIAL']
        df2.loc[(df2['Cliente'].str.contains('KENWORTH') & ~df2['Cliente'].str.contains('KENWORTH MEXICANA'), 'Clasificacion')] = 'CONCESIONARIOS'
        df2.loc[(df2['Cliente'] == 'KENWORTH MEXICANA', 'Clasificacion')] = 'KENMEX'
        df2.loc[(df2['Cliente'] == 'PACCAR PARTS MEXICO', 'Clasificacion')] = 'PACCAR PARTS'
        df2.loc[(df2['Cliente'] == 'DISTRIBUIDORA MEGAMAK', 'Clasificacion')] = 'MEGAMAK'
        df2.loc[((df2['Cliente'] == 'PACCAR FINANCIAL MEXICO') | (df2['Cliente'] == 'PACLEASE MEXICANA'), 'Clasificacion')] = 'PLM'
        df2.loc[(df2['Cliente'].str.contains('SEGUROS') | df2['Cliente'].str.contains('SEGURO') | (df2['Cliente'] == 'GRUPO NACIONAL PROVINCIAL'), 'Clasificacion')] = 'SEGUROS'
        df2.loc[(~df2['Cliente'].str.contains('|'.join(array_excepto_clientes)), 'Clasificacion')] = 'CLIENTES GENERALES'
        for i in df2:
            if 'fecha' in i.lower():
                
                try:
                    df2[i] = pd.to_datetime(df2[i], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    valor_loc = 1
                    for columna in df2:
                        if 'fecha_vencimiento' == columna.lower():
                            df2.insert(valor_loc, 'Semana', 'S-' + df2['Fecha_Vencimiento'].dt.isocalendar().week.map(str), False, **('loc', 'column', 'value', 'allow_duplicates'))
                        valor_loc += 1
                    for i in df2:
                        if 'fecha' in i.lower():
                            
                            try:
                                df2[i] = df2[i].dt.strftime('%d/%m/%Y')
                            finally:
                                continue
                                continue
                                continue
                                df2.columns = df2.columns.str.replace('_', ' ')
                                columnas_bol = df2.select_dtypes(bool, **('include',)).columns.tolist()
                                df2[columnas_bol] = df2[columnas_bol].astype(str)
                                if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                                    df2.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                                else:
                                    df2.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                                self.nombre_doc2 = 'CRG.xlsx'
                                CreditoGlobal = df2.copy()
                                CreditoGlobal.drop([
                                    'Clasificacion',
                                    'Semana'], 1, True, **('axis', 'inplace'))
                                CreditoGlobal['Mes'] = Variables().nombre_mes_actual_abreviado()
                                if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc2)).split('.')[1] == self.nombre_doc2.split('.')[1]:
                                    CreditoGlobal.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc2), False, **('index',))
                                    return None
                                None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc2), 'utf-8', False, **('encoding', 'index'))
                                return None



    __classcell__ = None

