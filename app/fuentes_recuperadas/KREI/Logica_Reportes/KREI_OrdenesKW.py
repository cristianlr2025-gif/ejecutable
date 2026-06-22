# Source Generated with Decompyle++
# File: Reports_Logic/KREI/Logica_Reportes/__pycache__/KREI_OrdenesKW.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from globalModulesShare.ContenedorVariables import Variables

class OrdenesServicioKWESTEKREI(Variables):
    
    def __init__(self):
        self.array_Garantia = [
            'KENWORTH MEXICANA',
            'PACCAR PARTS MEXICO',
            'DISTRIBUIDORA MEGAMAK']
        self.array_PLM = [
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA']
        self.array_excepto_clientes = [
            'KENWORTH',
            'PACCAR PARTS MEXICO',
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA',
            'DISTRIBUIDORA MEGAMAK',
            'SEGUROS',
            'SEGURO',
            'GRUPO NACIONAL PROVINCIAL']

    
    def OrdenesKWESTE_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'OSEKREI.xlsx')
        dfKWESTE = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        dfKWESTE = dfKWESTE.replace(';', '_', True, **('to_replace', 'value', 'regex'))
        dfKWESTE.columns = dfKWESTE.columns.str.replace(' ', '_')
        dfKWESTE.insert(5, 'Clasificacion_Cliente', 'CLIENTES GENERALES', False, **('loc', 'column', 'value', 'allow_duplicates'))
        dfKWESTE.loc[(dfKWESTE['Cliente'].str.contains('KENWORTH') & ~dfKWESTE['Cliente'].str.contains('KENWORTH MEXICANA'), 'Clasificacion_Cliente')] = 'CONCESIONARIOS'
        dfKWESTE.loc[(dfKWESTE['Cliente'].str.contains('|'.join(self.array_Garantia)), 'Clasificacion_Cliente')] = 'GARANTIA'
        dfKWESTE.loc[(dfKWESTE['Cliente'].str.contains('|'.join(self.array_PLM)), 'Clasificacion_Cliente')] = 'PLM'
        dfKWESTE.loc[(dfKWESTE['Cliente'] == 'KENWORTH DEL ESTE', 'Clasificacion_Cliente')] = 'CI'
        dfKWESTE.loc[((dfKWESTE['Cliente'] == 'PACCAR FINANCIAL MEXICO') | (dfKWESTE['Cliente'] == 'PACLEASE MEXICANA'), 'Clasificacion_Cliente')] = 'PLM'
        dfKWESTE.loc[(dfKWESTE['Cliente'].str.contains('SEGUROS') | dfKWESTE['Cliente'].str.contains('SEGURO') | (dfKWESTE['Cliente'] == 'GRUPO NACIONAL PROVINCIAL'), 'Clasificacion_Cliente')] = 'SEGUROS'
        for i in dfKWESTE:
            if 'fecha' in i.lower():
                
                try:
                    dfKWESTE[i] = pd.to_datetime(dfKWESTE[i], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    for i in dfKWESTE:
                        if 'fecha' in i.lower():
                            
                            try:
                                dfKWESTE[i] = dfKWESTE[i].dt.strftime('%d/%m/%Y')
                            finally:
                                continue
                                continue
                                continue
                                dfKWESTE = dfKWESTE.rename({
                                    'Número_Orden': 'num',
                                    'Unidad': 'UNI',
                                    'Subtotal_Ref_Sin_Facturar': 'sub' }, **('columns',))
                                dfKWESTE.insert(0, 'OS', 'OS', False, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWESTE.insert(2, 'Num Orden', dfKWESTE['OS'].map(str) + '' + dfKWESTE['num'].map(str), False, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWESTE.insert(3, 'UN', 'UN-', False, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWESTE.insert(5, 'Unidad', dfKWESTE['UN'].map(str) + '' + dfKWESTE['UNI'].map(str), True, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWESTE.drop([
                                    'OS',
                                    'num',
                                    'UN',
                                    'UNI'], 1, True, **('axis', 'inplace'))
                                columna = dfKWESTE.pop('sub')
                                dfKWESTE.insert(20, 'sub', columna)
                                dfKWESTE.insert(24, 'Total OS Pde Fact', dfKWESTE[[
                                    'MO',
                                    'CM',
                                    'TOT',
                                    'sub']].fillna(0).sum(1, **('axis',)), False, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWESTE['Total OS Pde Fact'] = dfKWESTE['Total OS Pde Fact'].apply((lambda x: '{:.2f}'.format(x)))
                                dfKWESTE['Total OS Pde Fact'] = dfKWESTE['Total OS Pde Fact'].astype(float).fillna(0)
                                dfKWESTE['Total OS Pde Fact'] = pd.to_numeric(dfKWESTE['Total OS Pde Fact'], 'coerce', **('errors',)).fillna(0)
                                dfKWESTE = dfKWESTE.rename({
                                    'sub': 'Subtotal_Ref_Sin_Facturar' }, **('columns',))
                                ultima_columna = dfKWESTE.columns.get_loc('TipoUnidad')
                                dfKWESTE = dfKWESTE.iloc[(:, :ultima_columna + 1)]
                                dfKWESTE.columns = dfKWESTE.columns.str.replace('_', ' ')
                                dfKWESTE.insert(0, 'Concesionario', 'KW ESTE', False, **('allow_duplicates',))
                                columnas_bol = dfKWESTE.select_dtypes(bool, **('include',)).columns.tolist()
                                dfKWESTE[columnas_bol] = dfKWESTE[columnas_bol].astype(str)
                                dfKWESTE.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_OrdenesDeServicio_KWESTE_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                                return None



    
    def OrdenesKWSUR_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'OSSKREI.xlsx')
        dfKWS = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        dfKWSUR = dfKWS.replace(';', '_', True, **('to_replace', 'value', 'regex'))
        dfKWSUR.columns = dfKWSUR.columns.str.replace(' ', '_')
        dfKWSUR.insert(5, 'Clasificacion_Cliente', 'CLIENTES GENERALES', False, **('loc', 'column', 'value', 'allow_duplicates'))
        dfKWSUR.loc[(dfKWSUR['Cliente'].str.contains('KENWORTH') & ~dfKWSUR['Cliente'].str.contains('KENWORTH MEXICANA'), 'Clasificacion_Cliente')] = 'CONCESIONARIOS'
        dfKWSUR.loc[(dfKWSUR['Cliente'].str.contains('|'.join(self.array_Garantia)), 'Clasificacion_Cliente')] = 'GARANTIA'
        dfKWSUR.loc[(dfKWSUR['Cliente'].str.contains('|'.join(self.array_PLM)), 'Clasificacion_Cliente')] = 'PLM'
        dfKWSUR.loc[(dfKWSUR['Cliente'] == 'KENWORTH DEL SUR', 'Clasificacion_Cliente')] = 'CI'
        dfKWSUR.loc[((dfKWSUR['Cliente'] == 'PACCAR FINANCIAL MEXICO') | (dfKWSUR['Cliente'] == 'PACLEASE MEXICANA'), 'Clasificacion_Cliente')] = 'PLM'
        dfKWSUR.loc[(dfKWSUR['Cliente'].str.contains('SEGUROS') | dfKWSUR['Cliente'].str.contains('SEGURO') | (dfKWSUR['Cliente'] == 'GRUPO NACIONAL PROVINCIAL'), 'Clasificacion_Cliente')] = 'SEGUROS'
        for i in dfKWSUR:
            if 'fecha' in i.lower():
                
                try:
                    dfKWSUR[i] = pd.to_datetime(dfKWSUR[i], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    for i in dfKWSUR:
                        if 'fecha' in i.lower():
                            
                            try:
                                dfKWSUR[i] = dfKWSUR[i].dt.strftime('%d/%m/%Y')
                            finally:
                                continue
                                continue
                                continue
                                dfKWSUR = dfKWSUR.rename({
                                    'Número_Orden': 'num',
                                    'Unidad': 'UNI',
                                    'Subtotal_Ref_Sin_Facturar': 'sub' }, **('columns',))
                                dfKWSUR.insert(0, 'OS', 'OS', False, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWSUR.insert(2, 'Num Orden', dfKWSUR['OS'].map(str) + '' + dfKWSUR['num'].map(str), False, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWSUR.insert(3, 'UN', 'UN-', False, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWSUR.insert(5, 'Unidad', dfKWSUR['UN'].map(str) + '' + dfKWSUR['UNI'].map(str), True, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWSUR.drop([
                                    'OS',
                                    'num',
                                    'UN',
                                    'UNI'], 1, True, **('axis', 'inplace'))
                                columna = dfKWSUR.pop('sub')
                                dfKWSUR.insert(20, 'sub', columna)
                                dfKWSUR.insert(24, 'Total OS Pde Fact', dfKWSUR[[
                                    'MO',
                                    'CM',
                                    'TOT',
                                    'sub']].fillna(0).sum(1, **('axis',)), False, **('loc', 'column', 'value', 'allow_duplicates'))
                                dfKWSUR['Total OS Pde Fact'] = dfKWSUR['Total OS Pde Fact'].apply((lambda x: '{:.2f}'.format(x)))
                                dfKWSUR['Total OS Pde Fact'] = dfKWSUR['Total OS Pde Fact'].astype(float).fillna(0)
                                dfKWSUR['Total OS Pde Fact'] = pd.to_numeric(dfKWSUR['Total OS Pde Fact'], 'coerce', **('errors',)).fillna(0)
                                dfKWSUR = dfKWSUR.rename({
                                    'sub': 'Subtotal_Ref_Sin_Facturar' }, **('columns',))
                                ultima_columna = dfKWSUR.columns.get_loc('TipoUnidad')
                                dfKWSUR = dfKWSUR.iloc[(:, :ultima_columna + 1)]
                                dfKWSUR.columns = dfKWSUR.columns.str.replace('_', ' ')
                                dfKWSUR.insert(0, 'Concesionario', 'KW SUR', False, **('allow_duplicates',))
                                columnas_bol = dfKWSUR.select_dtypes(bool, **('include',)).columns.tolist()
                                dfKWSUR[columnas_bol] = dfKWSUR[columnas_bol].astype(str)
                                dfKWSUR.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_OrdenesDeServicio_KWSUR_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                                return None




