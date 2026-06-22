# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/InventarioCosteado.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from globalModulesShare.ContenedorVariables import Variables

class InventarioCosteado(Variables):
    
    def __init__(self):
        self.nombre_doc = 'ICR.xlsx'
        self.nombre_doc2 = 'ICDR.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df2 = df[df.columns[0:33]].copy()
        df2.insert(27, 'Fecha_Hoy', Variables().date_movement_config_document(), False, **('loc', 'column', 'value', 'allow_duplicates'))
        for column_title in df2:
            if 'Fecha' in column_title:
                
                try:
                    df[column_title] = pd.to_datetime(df[column_title], 'coerce', **('errors',))
                finally:
                    continue
                    continue
                    continue
                    Antiguedad = df2['Fecha_Hoy'] - df2['Fecha Entrada']
                    df2.insert(28, 'Antigüedad', Antiguedad, False, **('loc', 'column', 'value', 'allow_duplicates'))
                    df2['Antigüedad'] = pd.to_numeric(df2['Antigüedad'].dt.days, 'integer', **('downcast',))
                    df2 = df2.sort_values([
                        'Antigüedad'], True, **('by', 'ascending'))
                    df2['ClasDias'] = ''
                    for index, valor in df2['Antigüedad'].items():
                        if valor < 0:
                            
                            try:
                                df2.loc[(index, 'Antigüedad')] = 0
                            finally:
                                continue
                                continue
                                continue
                                df2['ClasDias'] = None((lambda x = None: self.ClasDias(x)))
                                for i in df2:
                                    
                                    try:
                                        if 'Fecha Entrada' in i:
                                            df2[i] = df2[i].dt.strftime('%m/%d/%Y')
                                        elif 'Fecha' in i and 'Fecha Entrada' not in i:
                                            df2[i] = df2[i].dt.strftime('%d/%m/%Y')
                                    finally:
                                        continue
                                        continue
                                        df2.drop([
                                            'Fecha_Hoy'], 1, True, **('axis', 'inplace'))
                                        df_inventarioCosteado = df2.copy()
                                        columnas_bol = df_inventarioCosteado.select_dtypes(bool, **('include',)).columns.tolist()
                                        df_inventarioCosteado[columnas_bol] = df_inventarioCosteado[columnas_bol].astype(str)
                                        if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                                            df_inventarioCosteado.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                                        else:
                                            df_inventarioCosteado.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                                        df_inventarioCosteadoxDia = df2.copy()
                                        df_inventarioCosteadoxDia['Fecha Entrada'] = pd.to_datetime(df_inventarioCosteadoxDia['Fecha Entrada'], 'coerce', **('errors',))
                                        df_inventarioCosteadoxDia['Fecha Entrada'] = df_inventarioCosteadoxDia['Fecha Entrada'].dt.strftime('%d/%m/%Y')
                                        df_inventarioCosteadoxDia.drop([
                                            'Antigüedad',
                                            'ClasDias'], 1, True, **('axis', 'inplace'))
                                        df_inventarioCosteadoxDia['Fecha_Dias'] = Variables().date_movement_config_document()
                                        df_inventarioCosteadoxDia['ClasSF'] = ''
                                        df_inventarioCosteadoxDia['ClasSF'] = None((lambda fila = None: self.ClasSF_TipoDocumento(fila['TipoDocumento'], fila['ClasSF'])), 1, **('axis',))
                                        df_inventarioCosteadoxDia['ClasSF'] = None((lambda fila = None: self.ClasSF_Almacen(fila['Almacén'], fila['TipoDocumento'], fila['ClasSF'])), 1, **('axis',))
                                        df_inventarioCosteadoxDia['Fecha_Dias'] = pd.to_datetime(df_inventarioCosteadoxDia['Fecha_Dias'], 'coerce', **('errors',))
                                        df_inventarioCosteadoxDia['Fecha_Dias'] = df_inventarioCosteadoxDia['Fecha_Dias'].dt.strftime('%m/%d/%Y')
                                        df_inventarioCosteadoxDia['Mes'] = Variables().nombre_mes_actual_abreviado()
                                        columnas_bol = df_inventarioCosteadoxDia.select_dtypes(bool, **('include',)).columns.tolist()
                                        df_inventarioCosteadoxDia[columnas_bol] = df_inventarioCosteadoxDia[columnas_bol].astype(str)
                                        if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc2)).split('.')[1] == self.nombre_doc2.split('.')[1]:
                                            df_inventarioCosteadoxDia.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc2), False, **('index',))
                                            return None
                                        None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc2), 'utf-8', False, **('encoding', 'index'))
                                        return None




    
    def ClasDias(self, valor):
        if valor >= 0 and valor <= 90:
            return '1 a 90'
        if None >= 91 and valor <= 180:
            return '91 a 180'
        if None >= 181 and valor <= 270:
            return '181 a 270'
        if None >= 271 and valor <= 360:
            return '271 a 360'
        if None >= 361:
            return 'Mas de 360'

    
    def ClasSF_TipoDocumento(self, valor_TipoDocumento, valor_almacen):
        if valor_TipoDocumento.lower() == 'inventario':
            return 'Almacen'
        if None.lower() == 'requisiciones':
            return 'Requisiciones'
        if None.lower() == 'salidas en vale':
            return 'Salidas en Vale'
        if (None.lower() == 'traspaso de entrada') | (valor_TipoDocumento.lower() == 'traspaso de salida'):
            return 'Traspaso'
        if None.lower() == 'venta':
            return 'Venta'

    
    def ClasSF_Almacen(self, valor_almacen, tipo_documento, valor_clasSF):
        if 'consigna' in valor_almacen.lower() and 'inventario' in tipo_documento.lower():
            return 'Consignas'
        if (None in valor_almacen.lower() or 'rescate' in valor_almacen.lower()) and 'inventario' in tipo_documento.lower():
            return 'Rescates'


