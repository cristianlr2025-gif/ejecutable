# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/ServicioDetallado.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from Variables.ContenedorVariables import Variables

class ServicioDetallado(Variables):
    
    def __init__(self = None):
        super().__init__()
        array_columns2 = [
            'DepaVenta',
            'Depa']
        array_Garantia = [
            'KENWORTH MEXICANA',
            'PACCAR PARTS MEXICO',
            'DISTRIBUIDORA MEGAMAK']
        array_PLM = [
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA']
        self.nombre_doc = 'SDS.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        pt = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        pt = pt.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df = pt.copy()
        df.insert(5, 'Fecha_Movimiento', Variables().date_movement_config_document(), True, **('loc', 'column', 'value', 'allow_duplicates'))
        df.insert(6, 'Mes', Variables().nombre_mes(), True, **('loc', 'column', 'value', 'allow_duplicates'))
        df.insert(3, 'Clasificacion Cliente', 'CLIENTES GENERALES', False, **('allow_duplicates',))
        y = 20
        for i in array_columns2:
            df.insert(y, i, '', False, **('loc', 'column', 'value', 'allow_duplicates'))
            y = y + 1
        df['Cliente'].fillna('', True, **('inplace',))
        df.loc[(df['Cliente'].str.contains('KENWORTH') & ~df['Cliente'].str.contains('KENWORTH MEXICANA') & ~df['Cliente'].str.contains('KENWORTH DISTRIBUIDORA DE SONORA'), 'Clasificacion Cliente')] = 'CONCESIONARIOS'
        df.loc[(df['Cliente'].str.contains('|'.join(array_Garantia)), 'Clasificacion Cliente')] = 'GARANTIA'
        df.loc[(df['Cliente'].str.contains('|'.join(array_PLM)), 'Clasificacion Cliente')] = 'PLM'
        df.loc[((df['Cliente'] == 'KENWORTH DISTRIBUIDORA DE SONORA') | (df['Cliente'] == ''), 'Clasificacion Cliente')] = 'CI'
        df.loc[(df['Cliente'].str.contains('SEGUROS') | df['Cliente'].str.contains('SEGURO') | (df['Cliente'] == 'GRUPO NACIONAL PROVINCIAL'), 'Clasificacion Cliente')] = 'SEGUROS'
        df['Unidad'].fillna('', True, **('inplace',))
        unidad = 'UN-' + df['Unidad'].map(str)
        numero_orden = 'OS' + df['Número Orden'].astype(str).str.split('.').str[0].replace('nan', '').fillna('')
        df['Unidad'] = unidad
        df['Número Orden'] = numero_orden
        df.loc[(df['Vendedor'] == 'TALLER OBREGON', 'DepaVenta')] = 'Taller'
        df.loc[(df['Vendedor'] == 'MANUEL BELTRAN', 'DepaVenta')] = 'Taller'
        df.loc[(df['Vendedor'] == 'MEDINA OCHOA FRANCISCO JAVIER', 'DepaVenta')] = 'Taller'
        df.loc[(df['Vendedor'] == 'TALLER HERMOSILLO', 'DepaVenta')] = 'Taller'
        df.loc[(df['Vendedor'] == 'TALLER NOGALES', 'DepaVenta')] = 'Taller'
        df.loc[(df['Vendedor'] == 'RENE ALEJANDRO ACOSTA VALENZUELA', 'DepaVenta')] = 'Taller'
        df.loc[(df['Vendedor'] == 'BALDENEGRO ARVAYO MIGUEL BAUDELIO', 'DepaVenta')] = 'Taller'
        df.loc[(df['Vendedor'] == 'TALLER OBREGON', 'Depa')] = 'Taller Obregon'
        df.loc[(df['Vendedor'] == 'MANUEL BELTRAN', 'Depa')] = 'Taller Obregon'
        df.loc[(df['Vendedor'] == 'MEDINA OCHOA FRANCISCO JAVIER', 'Depa')] = 'Taller Obregon'
        df.loc[(df['Vendedor'] == 'TALLER HERMOSILLO', 'Depa')] = 'Taller Hermosillo'
        df.loc[(df['Vendedor'] == 'TALLER NOGALES', 'Depa')] = 'Taller Nogales'
        df.loc[(df['Vendedor'] == 'RENE ALEJANDRO ACOSTA VALENZUELA', 'Depa')] = 'Taller Nogales'
        df.loc[(df['Vendedor'] == 'BALDENEGRO ARVAYO MIGUEL BAUDELIO', 'Depa')] = 'Taller Hermosillo'
        df.loc[(df['Vendedor'] == 'CARROCERIA HERMOSILLO', 'DepaVenta')] = 'Carroceria'
        df.loc[(df['Vendedor'] == 'TALLER DE CARR. Y PINT.', 'DepaVenta')] = 'Carroceria'
        df.loc[(df['Vendedor'] == 'CARROCERIA HERMOSILLO', 'Depa')] = 'Carroceria Hermosillo'
        df.loc[(df['Vendedor'] == 'TALLER DE CARR. Y PINT.', 'Depa')] = 'Carroceria Hermosillo'
        for column_title in df:
            if 'Fecha' in column_title:
                
                try:
                    df[column_title] = df[column_title].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    columnas_bol = df.select_dtypes(bool, **('include',)).columns.tolist()
                    df[columnas_bol] = df[columnas_bol].astype(str)
                    df.drop([
                        'Hora Docto.',
                        'Fecha Cancelación',
                        'Id. Paquete',
                        'Paquete',
                        'Descripción Paquete',
                        'Cantidad Paquete',
                        'Subtotal Paquete',
                        'Saldo'], 1, True, **('axis', 'inplace'))
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                        df.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                        return None
                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                    return None


    __classcell__ = None

