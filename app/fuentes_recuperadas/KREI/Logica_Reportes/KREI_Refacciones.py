# Source Generated with Decompyle++
# File: Reports_Logic/KREI/Logica_Reportes/__pycache__/KREI_Refacciones.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from globalModulesShare.ContenedorVariables import Variables

class RefaccionesKWESTEKREI(Variables):
    
    def RefaccionesKWESTE_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'REKREI.xlsx')
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df.drop([
            '% Margen',
            'Meta Ventas Por Vendedor',
            'Meta Margen Por Vendedor',
            'Meta Cantidad Por Vendedor',
            'Meta Ventas Por Sucursal',
            'Meta Margen Por Sucursal',
            'Meta Cantidad Por Sucursal',
            '% Comisión Por Margen',
            '% Comisión Por Ventas',
            'Comisión Por Margen',
            'Comisión Por Ventas',
            'EsBonificacion',
            'IdUsuario',
            'IdPaquete',
            'Paquete',
            'Descripción Paquete',
            'Cantidad Paquete',
            'Subtotal Paquete',
            'Potencial Total',
            'Tipo de Cambio del día',
            'OCCliente',
            '% Margen Sin Descuento'], 1, True, **('axis', 'inplace'))
        df_nuevo = df[df.columns[0:93]].copy()
        df_nuevo.insert(0, 'Concesionario', 'KW ESTE', False, **('allow_duplicates',))
        for i in df_nuevo:
            if 'fecha' in i.lower():
                
                try:
                    df_nuevo[i] = pd.to_datetime(df_nuevo[i], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    for i in df_nuevo:
                        if 'fecha' in i.lower():
                            
                            try:
                                df_nuevo[i] = df_nuevo[i].dt.strftime('%d/%m/%Y')
                            finally:
                                continue
                                continue
                                continue
                                columnas_bol = df_nuevo.select_dtypes(bool, **('include',)).columns.tolist()
                                df_nuevo[columnas_bol] = df_nuevo[columnas_bol].astype(str)
                                df_nuevo.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_Refacciones_KWESTE_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                                return None



    
    def RefaccionesKWSUR_KREI(self):
        path = os.path.join(Variables().ruta_Trabajo, 'RSKREI.xlsx')
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df.drop([
            '% Margen',
            'Meta Ventas Por Vendedor',
            'Meta Margen Por Vendedor',
            'Meta Cantidad Por Vendedor',
            'Meta Ventas Por Sucursal',
            'Meta Margen Por Sucursal',
            'Meta Cantidad Por Sucursal',
            '% Comisión Por Margen',
            '% Comisión Por Ventas',
            'Comisión Por Margen',
            'Comisión Por Ventas',
            'EsBonificacion',
            'IdUsuario',
            'IdPaquete',
            'Paquete',
            'Descripción Paquete',
            'Cantidad Paquete',
            'Subtotal Paquete',
            'Potencial Total',
            'Tipo de Cambio del día',
            'OCCliente',
            '% Margen Sin Descuento'], 1, True, **('axis', 'inplace'))
        df_nuevo = df[df.columns[0:93]].copy()
        df_nuevo.insert(0, 'Concesionario', 'KW SUR', False, **('allow_duplicates',))
        for i in df_nuevo:
            if 'fecha' in i.lower():
                
                try:
                    df_nuevo[i] = pd.to_datetime(df_nuevo[i], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    for i in df_nuevo:
                        if 'fecha' in i.lower():
                            
                            try:
                                df_nuevo[i] = df_nuevo[i].dt.strftime('%d/%m/%Y')
                            finally:
                                continue
                                continue
                                continue
                                columnas_bol = df_nuevo.select_dtypes(bool, **('include',)).columns.tolist()
                                df_nuevo[columnas_bol] = df_nuevo[columnas_bol].astype(str)
                                df_nuevo.to_excel(os.path.join(Variables().ruta_procesados, f'''KREI_Refacciones_KWSUR_RMPG_{Variables().FechaExternsionGuardar()}.xlsx'''), False, **('index',))
                                return None




