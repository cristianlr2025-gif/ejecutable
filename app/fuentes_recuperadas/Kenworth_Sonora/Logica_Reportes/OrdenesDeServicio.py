# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/OrdenesDeServicio.cpython-310.pyc (Python 3.10)

from decimal import Decimal
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
import os
import pandas as pd
from datetime import *
import numpy as np
from Variables.ContenedorVariables import Variables

class OrdenesDeServicio(Variables):
    
    def __init__(self = None):
        super().__init__()
        self.nombre_doc = 'OSS.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df.columns = df.columns.str.replace(' ', '_')
        df2 = df.copy()
        array_Garantia = [
            'KENWORTH MEXICANA',
            'PACCAR PARTS MEXICO',
            'DISTRIBUIDORA MEGAMAK']
        array_PLM = [
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA']
        df2.insert(5, 'Clasificacion_Cliente', 'CLIENTES GENERALES', False, **('loc', 'column', 'value', 'allow_duplicates'))
        df2.loc[(df2['Cliente'].str.contains('KENWORTH') & ~df2['Cliente'].str.contains('KENWORTH MEXICANA') & ~df2['Cliente'].str.contains('KENWORTH DISTRIBUIDORA DE SONORA'), 'Clasificacion_Cliente')] = 'CONCESIONARIOS'
        df2.loc[(df2['Cliente'].str.contains('|'.join(array_Garantia)), 'Clasificacion_Cliente')] = 'GARANTIA'
        df2.loc[(df2['Cliente'].str.contains('|'.join(array_PLM)), 'Clasificacion_Cliente')] = 'PLM'
        df2.loc[(df2['Cliente'] == 'KENWORTH DISTRIBUIDORA DE SONORA', 'Clasificacion_Cliente')] = 'CI'
        df2.loc[(df2['Cliente'].str.contains('SEGUROS') | df2['Cliente'].str.contains('SEGURO') | (df2['Cliente'] == 'GRUPO NACIONAL PROVINCIAL'), 'Clasificacion_Cliente')] = 'SEGUROS'
        QuitamosGarantia = df2.query("~(Clasificacion_Cliente == ['GARANTIA'])").copy()
        TomamosGarantia = df2.query("Clasificacion_Cliente == ['GARANTIA']").copy()
        QuitamosGarantia.loc[(QuitamosGarantia['Tipo_Servicio'].str.contains('Rescate Externo'), 'Clasificacion_Cliente')] = 'RESCATES EXTERNOS'
        QuitamosGarantia.loc[(QuitamosGarantia['Tipo_Servicio'].str.contains('Rescate Avalado'), 'Clasificacion_Cliente')] = 'RESCATES AVALADOS'
        QuitamosGarantia.loc[(QuitamosGarantia['Tipo_Servicio'].str.contains('Taller Móvil'), 'Clasificacion_Cliente')] = 'TALLER MOVIL'
        claficicacion_tipo_servicio = pd.concat([
            QuitamosGarantia,
            TomamosGarantia], 'inner', **('join',))
        NumOrden = 'OS' + claficicacion_tipo_servicio['Número_Orden'].map(str)
        Unidad = 'UN-' + claficicacion_tipo_servicio['Unidad'].map(str)
        claficicacion_tipo_servicio.insert(0, 'Num_Orden', NumOrden, True, **('allow_duplicates',))
        claficicacion_tipo_servicio['Unidad'] = Unidad
        claficicacion_tipo_servicio.drop([
            'Número_Orden',
            'Folio_Cotizaciones'], 1, True, **('axis', 'inplace'))
        ultima_columna = claficicacion_tipo_servicio.columns.get_loc('Estado_Orden_Global')
        claficicacion_tipo_servicio = claficicacion_tipo_servicio.iloc[(:, :ultima_columna + 1)]
        Clasificacion_Venta = claficicacion_tipo_servicio['Clasificacion_Cliente']
        claficicacion_tipo_servicio.insert(6, 'Clasificacion_Venta', Clasificacion_Venta, False, **('allow_duplicates',))
        for i in claficicacion_tipo_servicio:
            if 'fecha' in i.lower():
                claficicacion_tipo_servicio[i] = pd.to_datetime(claficicacion_tipo_servicio[i], 'coerce', **('errors',))
        columna = claficicacion_tipo_servicio.pop('Subtotal_Ref_Sin_Facturar')
        claficicacion_tipo_servicio.insert(21, 'Subtotal_Ref_Sin_Facturar', columna)
        claficicacion_tipo_servicio.insert(25, 'Total OS Pde Fact', claficicacion_tipo_servicio[[
            'MO',
            'CM',
            'TOT',
            'Subtotal_Ref_Sin_Facturar']].fillna(0).sum(1, **('axis',)), False, **('loc', 'column', 'value', 'allow_duplicates'))
        claficicacion_tipo_servicio['Total OS Pde Fact'] = claficicacion_tipo_servicio['Total OS Pde Fact'].apply((lambda x: '{:.2f}'.format(x)))
        claficicacion_tipo_servicio['Total OS Pde Fact'] = claficicacion_tipo_servicio['Total OS Pde Fact'].astype(float).fillna(0)
        claficicacion_tipo_servicio.columns = claficicacion_tipo_servicio.columns.str.replace('_', ' ')
        for col_fecha in claficicacion_tipo_servicio:
            if 'fecha' in col_fecha.lower():
                
                try:
                    claficicacion_tipo_servicio[col_fecha] = claficicacion_tipo_servicio[col_fecha].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    columnas_bol = claficicacion_tipo_servicio.select_dtypes(bool, **('include',)).columns.tolist()
                    claficicacion_tipo_servicio[columnas_bol] = claficicacion_tipo_servicio[columnas_bol].astype(str)
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                        claficicacion_tipo_servicio.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                        return None
                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                    return None


    __classcell__ = None

