# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/PagosClientes.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from globalModulesShare.ContenedorVariables import Variables

class PagosClientes(Variables):
    
    def __init__(self):
        self.ruta = os.path.join(Variables().ruta_deapoyo, 'JsonObjetivos.json')
        self.columnas_objetivo = []
        self.objetivos = pd.DataFrame()
        self.nombre_doc = 'PCR.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        d = df.copy()
        d.drop({
            'Hora Pago',
            'Observaciones Pago',
            'DocumentoMSC',
            'Referencia Forma de Pago',
            'Referencia',
            'Sucursal Responsable',
            'Días Plazo'}, 1, True, **('axis', 'inplace'))
        d.columns = d.columns.str.replace(' ', '_')
        d.insert(4, 'Fecha_Movimiento', Variables().date_movement_config_document(), False, **('loc', 'column', 'value', 'allow_duplicates'))
        for dato in d['CuentaBancaria']:
            
            try:
                if dato.isdigit() == True:
                    pass
            finally:
                continue
                d['CuentaBancaria'] = d['CuentaBancaria'].replace(dato, 0)
                continue
                continue
                x = 0
                for columnas in d:
                    if columnas == 'Sucursal_Factura':
                        d.insert(x + 1, 'CLASS_SUCURSAL', 'OTROS', False, **('loc', 'column', 'value', 'allow_duplicates'))
                    else:
                        x = x + 1
                    d['Objetivo'] = 0
                    credito = d['Forma_Pago_Factura'] == 'Crédito'
                    contado = d['Forma_Pago_Factura'] == 'Contado'
                    d.loc[(credito & (d['Usuario_Aplicó'] == 'DANIEL ALEJANDRO JACINTO LOPEZ') & (d['Tipo_Docto.'] == 'Nota de cargo'), 'CLASS_SUCURSAL')] = '12 NOTA DE CARGO'
                    d.loc[(credito & (d['Cliente_Pago'] == 'RECICLADORA INDUSTRIAL DE ACUMULADORES'), 'CLASS_SUCURSAL')] = '12 NOTA DE CARGO'
                    d.loc[(credito & (d['Usuario_Aplicó'] == 'DANIEL ALEJANDRO JACINTO LOPEZ') & d['Cliente_Pago'].isin([
                        'PACLEASE MEXICANA',
                        'PACCAR FINANCIAL MEXICO']) & (d['Tipo_Docto.'] == 'Factura') & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO']) & (d['CLASS_SUCURSAL'] == 'OTROS'), 'CLASS_SUCURSAL')] = '11 PACLEASE'
                    d.loc[(credito & (d['Usuario_Aplicó'] == 'DANIEL ALEJANDRO JACINTO LOPEZ') & d['Cliente_Pago'].str.contains('PACCAR PARTS MEXICO') & (d['Tipo_Docto.'] == 'Factura') & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO',
                        'ADMINISTRACION']) & (d['CLASS_SUCURSAL'] == 'OTROS'), 'CLASS_SUCURSAL')] = '09 GARANTIAS PACCAR PARTS'
                    d.loc[(credito & (d['Usuario_Aplicó'] == 'DANIEL ALEJANDRO JACINTO LOPEZ') & d['Cliente_Pago'].str.contains('ALESSO') & (d['Tipo_Docto.'] == 'Factura') & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO',
                        'ADMINISTRACION']) & (d['CLASS_SUCURSAL'] == 'OTROS'), 'CLASS_SUCURSAL')] = '08 ALESSO'
                    d.loc[(credito & (d['Usuario_Aplicó'] == 'DANIEL ALEJANDRO JACINTO LOPEZ') & d['Cliente_Pago'].str.contains('KENWORTH MEXICANA') & (d['Tipo_Docto.'] == 'Factura') & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO',
                        'ADMINISTRACION']) & (d['CLASS_SUCURSAL'] == 'OTROS'), 'CLASS_SUCURSAL')] = '07 GARANTIAS KENMEX'
                    d.loc[(credito & d['Id_Cliente_Pago'].isin([
                        552,
                        799,
                        1357,
                        1362,
                        1171,
                        1170,
                        1169,
                        1517,
                        557,
                        1259,
                        1514]) & (d['Tipo_Docto.'] == 'Factura') & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO']) & (d['CLASS_SUCURSAL'] == 'OTROS'), 'CLASS_SUCURSAL')] = '05 CLIENTE ESPECIAL'
                    d.loc[(credito & (d['Usuario_Aplicó'] == 'GUADALUPE JUAREZ') & d['Tipo_Docto.'].isin([
                        'Factura']) & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO']) & (d['CLASS_SUCURSAL'] == 'OTROS'), 'CLASS_SUCURSAL')] = '04 PIEDRAS NEGRAS'
                    d.loc[(credito & (d['Usuario_Aplicó'] == 'ELIZABETH GONZALEZ FERNANDEZ') & d['Tipo_Docto.'].isin([
                        'Factura']) & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO']) & (d['CLASS_SUCURSAL'] == 'OTROS'), 'CLASS_SUCURSAL')] = '03 MATAMOROS'
                    d.loc[(credito & (d['Usuario_Aplicó'] == 'ALEYDA DE LA CRUZ MENDOZA') & d['Tipo_Docto.'].isin([
                        'Factura']) & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO']) & (d['CLASS_SUCURSAL'] == 'OTROS'), 'CLASS_SUCURSAL')] = '02 REYNOSA'
                    d.loc[(credito & d['Usuario_Aplicó'].isin([
                        'LESLY MARTINEZ MARTINEZ PARTIDA',
                        'VIVIAN IVETTE ROJO GARCIA']) & d['Tipo_Docto.'].isin([
                        'Factura']) & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO']) & (d['CLASS_SUCURSAL'] == 'OTROS'), 'CLASS_SUCURSAL')] = '01 NUEVO LAREDO'
                    d.loc[(contado & d['Tipo_Docto.'].isin([
                        'Factura']) & d['Departamento'].isin([
                        'REFACCIONES',
                        'TALLER DE SERVICIO']), 'CLASS_SUCURSAL')] = '06 CONTADO'
                    data = self.fila_objetivo(d)
                    for fecha in data:
                        if 'Fecha' in fecha:
                            
                            try:
                                data[fecha] = pd.to_datetime(data[fecha], 'coerce', **('errors',))
                                data[fecha] = data[fecha].dt.strftime('%d/%m/%Y')
                            finally:
                                continue
                                continue
                                continue
                                columnas_bol = data.select_dtypes(bool, **('include',)).columns.tolist()
                                data[columnas_bol] = data[columnas_bol].astype(str)
                                if os.path.exists(self.ruta):
                                    
                                    try:
                                        df_json = pd.read_json(self.ruta)
                                        for indice, fila in df_json.iterrows():
                                            sucursal_json = fila['Sucursal']
                                            objetivo_json = fila['Objetivo']
                                            if sucursal_json in data['CLASS_SUCURSAL'].values.tolist():
                                                data.loc[(data['CLASS_SUCURSAL'] == sucursal_json, 'Objetivo')] = objetivo_json
                                                continue
                                    finally:
                                        pass
                                    data.columns = data.columns.str.replace('_', ' ')
                                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                                        data.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                                        return None
                                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                                    return None




    
    def fila_objetivo(self, dataframe_completo):
        for i in dataframe_completo.columns:
            nombre_columna = i
            if dataframe_completo[nombre_columna].dtypes == 'object' and nombre_columna == 'Usuario_Aplicó':
                self.objetivos[nombre_columna] = [
                    'DANIA VARGAS ROSAS']
                continue
            if dataframe_completo[nombre_columna].dtypes == 'object' and nombre_columna == 'CLASS_SUCURSAL':
                self.objetivos[nombre_columna] = [
                    'Objetivo']
                continue
            if dataframe_completo[nombre_columna].dtypes == 'object' and nombre_columna == 'Departamento':
                self.objetivos[nombre_columna] = [
                    'KWRB']
                continue
            if dataframe_completo[nombre_columna].dtypes == 'int64':
                self.objetivos[nombre_columna] = [
                    '0']
                continue
            if dataframe_completo[nombre_columna].dtypes == 'float64':
                self.objetivos[nombre_columna] = [
                    '0.0']
                continue
            if nombre_columna == 'Mes':
                self.objetivos[nombre_columna] = Variables().nombre_mes()
                continue
            if nombre_columna == 'Fecha_Pago' or nombre_columna == 'Fecha_Movimiento':
                self.objetivos[nombre_columna] = [
                    Variables().date_movement_config_document()]
                continue
            self.objetivos[nombre_columna] = [
                '']
        DataFrameConObjetivo = pd.concat([
            dataframe_completo,
            self.objetivos], 'inner', **('join',))
        return DataFrameConObjetivo


