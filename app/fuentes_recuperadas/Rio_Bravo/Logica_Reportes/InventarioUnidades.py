# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/InventarioUnidades.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from globalModulesShare.ContenedorVariables import Variables

class InventarioUnidades(Variables):
    
    def __init__(self):
        self.nombre_doc = 'IUR.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df1 = df.copy()
        df1.columns = df1.columns.str.replace(' ', '_')
        df1.drop([
            'Serie_Motor',
            'Int._Diario',
            'Fecha_Vencimiento',
            'Importe_Inventario_Moneda_Local',
            'Moneda_Artículo',
            'Fact._Compra_TipoCambio',
            'Fact._Compra_Moneda'], 1, True, **('axis', 'inplace'))
        df1.insert(5, 'Año Modelo', 'AM' + df1['Año_Modelo'].map(str), True, **('loc', 'column', 'value', 'allow_duplicates'))
        col_serie = 'S-' + df1['Serie'].map(str)
        df1['Serie'] = col_serie
        df1['TipoInv'] = None((lambda x = None: self.ClasificacionTipoInv(x)))
        for i in df1:
            
            try:
                if 'f.' in i.lower():
                    df1[i] = pd.to_datetime(df1[i], 'coerce', **('errors',))
                    df1[i] = df1[i].dt.strftime('%d/%m/%Y')
            finally:
                continue
                continue
                continue
                df1.drop([
                    'Año_Modelo'], 1, True, **('axis', 'inplace'))
                columnas_bol = df1.select_dtypes(bool, **('include',)).columns.tolist()
                df1[columnas_bol] = df1[columnas_bol].astype(str)
                df1.columns = df1.columns.str.replace('_', ' ')
                if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                    df1.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                    return None
                None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                return None


    
    def ClasificacionTipoInv(self, valor):
        if valor == 'Factura':
            return 'Propia'


