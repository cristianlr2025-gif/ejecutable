# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/VentasOrdenesServicio.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from Variables.ContenedorVariables import Variables

class VentasServicio(Variables):
    
    def __init__(self = None):
        super().__init__()
        self.nombre_doc = 'VSS.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df.insert(5, 'Fecha Hoy', Variables().date_movement_config_document(), False, **('loc', 'column', 'value', 'allow_duplicates'))
        df['Número Orden'].fillna('', True, **('inplace',))
        self.numero_orden = 'OS' + df['Número Orden'].astype(str).str.split('.').str[0]
        df['Unidad'].fillna('', True, **('inplace',))
        self.unidad = 'UN-' + df['Unidad'].astype(str)
        df['Número Orden'] = self.numero_orden
        df['Unidad'] = self.unidad
        df[[
            'Departamento Venta',
            'Depa']] = None((lambda fila = None: pd.Series(self.clasificacion_departamentos(fila['Sucursal'], fila['Vendedor']))), 1, **('axis',))
        for i in df:
            if 'fecha' in i.lower():
                
                try:
                    df[i] = pd.to_datetime(df[i], '%d/%m/%Y', 'coerce', **('format', 'errors')).dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    columnas_bol = df.select_dtypes(bool, **('include',)).columns.tolist()
                    df[columnas_bol] = df[columnas_bol].astype(str)
                    df.insert(29, 'Departamento Venta', df.pop('Departamento Venta'))
                    df.insert(30, 'Depa', df.pop('Depa'))
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                        df.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                        return None
                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                    return None


    
    def clasificacion_departamentos(self, sucursal, vendedor):
        taller = 'Taller'
        carroceria = 'Carroceria'
        depa_taller = f'''{taller} {sucursal}'''
        depa_carroceria = f'''{carroceria} {sucursal}'''
        if carroceria.upper() in vendedor:
            return (carroceria, depa_carroceria)
        return (None, depa_taller)

    __classcell__ = None

