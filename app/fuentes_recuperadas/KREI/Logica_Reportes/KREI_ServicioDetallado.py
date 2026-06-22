# Source Generated with Decompyle++
# File: Reports_Logic/KREI/Logica_Reportes/__pycache__/KREI_ServicioDetallado.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from globalModulesShare.ContenedorVariables import Variables

class ServicioDetalladoKWESTEKREI(Variables):
    
    def ServicioDetalladoKWESTE_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'SDEKREI.xlsx')
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df = df.rename({
            'Número Orden': 'NO',
            'Unidad': 'U' }, **('columns',))
        df.insert(1, 'Columna_Fantasma1', '', False, **('loc', 'column', 'value', 'allow_duplicates'))
        df['Columna_Fantasma2'] = ''
        df['Fecha_Movimiento'] = Variables().date_movement_config_document()
        df.insert(18, 'Número Orden', 'OS' + df['NO'].map(str).str.split('.').str[0], False, **('loc', 'column', 'value', 'allow_duplicates'))
        df.insert(21, 'Unidad', 'UN-' + df['U'].map(str).str.split('.').str[0], False, **('loc', 'column', 'value', 'allow_duplicates'))
        df.drop([
            'Hora Docto.',
            'NO',
            'U',
            'Fecha Cancelación',
            'Fecha Inicio Garantía',
            'Fecha Fin Garantía',
            'Id. Paquete',
            'Paquete',
            'Descripción Paquete',
            'Cantidad Paquete',
            'Subtotal Paquete',
            'Saldo'], 1, True, **('axis', 'inplace'))
        for column_title in df:
            if 'Fecha' in column_title:
                
                try:
                    df[column_title] = df[column_title].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    df.insert(0, 'Concesionario', 'ESTE', False, **('allow_duplicates',))
                    columnas_bol = df.select_dtypes(bool, **('include',)).columns.tolist()
                    df[columnas_bol] = df[columnas_bol].astype(str)
                    df.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_ServicioDetallado_ESTE_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                    return None


    
    def ServicioDetalladoKWSUR_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'SDSKREI.xlsx')
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df = df.rename({
            'Número Orden': 'NO',
            'Unidad': 'U' }, **('columns',))
        df.insert(1, 'Columna_Fantasma1', '', False, **('loc', 'column', 'value', 'allow_duplicates'))
        df['Columna_Fantasma2'] = ''
        df['Fecha_Movimiento'] = Variables().date_movement_config_document()
        df.insert(18, 'Número Orden', 'OS' + df['NO'].map(str).str.split('.').str[0], False, **('loc', 'column', 'value', 'allow_duplicates'))
        df.insert(21, 'Unidad', 'UN-' + df['U'].map(str).str.split('.').str[0], False, **('loc', 'column', 'value', 'allow_duplicates'))
        df.drop([
            'Hora Docto.',
            'NO',
            'U',
            'Fecha Cancelación',
            'Fecha Inicio Garantía',
            'Fecha Fin Garantía',
            'Id. Paquete',
            'Paquete',
            'Descripción Paquete',
            'Cantidad Paquete',
            'Subtotal Paquete',
            'Saldo'], 1, True, **('axis', 'inplace'))
        for column_title in df:
            if 'Fecha' in column_title:
                
                try:
                    df[column_title] = df[column_title].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    df.insert(0, 'Concesionario', 'SUR', False, **('allow_duplicates',))
                    columnas_bol = df.select_dtypes(bool, **('include',)).columns.tolist()
                    df[columnas_bol] = df[columnas_bol].astype(str)
                    df.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_ServicioDetallado_SUR_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                    return None



