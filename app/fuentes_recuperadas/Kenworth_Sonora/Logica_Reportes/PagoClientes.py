# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/PagoClientes.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from Variables.ContenedorVariables import *

class PagosDeClientes(Variables):
    
    def __init__(self = None):
        super().__init__()
        self.ruta = os.path.join(Variables().ruta_deapoyo, 'JsonObjetivos.json')
        self.nombre_doc = 'PCS.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df.drop({
            'Observaciones Pago',
            'Días Plazo',
            'Referencia Forma de Pago',
            'Hora Pago',
            'DocumentoMSC',
            'Referencia',
            'Sucursal Responsable'}, 1, True, **('axis', 'inplace'))
        df = df.rename({
            'Tipo Docto.': 'Tipo Docto' }, **('columns',))
        df.columns = df.columns.str.replace(' ', '_')
        df.insert(4, 'Fecha_Movimiento', Variables().date_movement_config_document(), True, **('loc', 'column', 'value', 'allow_duplicates'))
        for i in df:
            if 'Fecha' in i:
                df[i] = pd.to_datetime(df[i], 'coerce', **('errors',))
                df[i] = df[i].dt.strftime('%d/%m/%Y')
                continue
        for dato in df['CuentaBancaria']:
            
            try:
                if dato.isdigit() == True:
                    pass
            finally:
                continue
                df['CuentaBancaria'] = df['CuentaBancaria'].replace(dato, 0)
                continue
                continue
                columnas_bol = df.select_dtypes(bool, **('include',)).columns.tolist()
                df[columnas_bol] = df[columnas_bol].astype(str)
                df['Objetivo'] = ''
                df.columns = df.columns.str.replace(' ', '_')
                df_completo = df.copy()
                df_completo.columns = df_completo.columns.str.replace('_', ' ')
                if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                    df_completo.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                    return None
                None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                return None


    __classcell__ = None

