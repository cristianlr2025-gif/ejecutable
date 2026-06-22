# Source Generated with Decompyle++
# File: Reports_Logic/Kenworth_Sonora/Logica_Reportes/__pycache__/TrabajosPorEstado.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from Variables.ContenedorVariables import Variables

class TrabajosPorEstado(Variables):
    
    def __init__(self = None):
        super().__init__()
        array_Garantia = [
            'KENWORTH MEXICANA',
            'PACCAR PARTS MEXICO',
            'DISTRIBUIDORA MEGAMAK']
        array_PLM = [
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA']
        self.nombre_doc = 'TES.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df.columns = df.columns.str.replace(' ', '_')
        df2 = df.copy()
        df2.insert(5, 'Clasificacion_Cliente', 'CLIENTES GENERALES', False, **('loc', 'column', 'value', 'allow_duplicates'))
        df2.loc[(df2['Cliente_Trabajo'].str.contains('KENWORTH') & ~df2['Cliente_Trabajo'].str.contains('KENWORTH MEXICANA') & ~df2['Cliente_Trabajo'].str.contains('KENWORTH DISTRIBUIDORA DE SONORA'), 'Clasificacion_Cliente')] = 'CONCESIONARIOS'
        df2.loc[(df2['Cliente_Trabajo'].str.contains('|'.join(array_Garantia)), 'Clasificacion_Cliente')] = 'GARANTIA'
        df2.loc[(df2['Cliente_Trabajo'].str.contains('|'.join(array_PLM)), 'Clasificacion_Cliente')] = 'PLM'
        df2.loc[(df2['Cliente_Trabajo'] == 'KENWORTH DISTRIBUIDORA DE SONORA', 'Clasificacion_Cliente')] = 'CI'
        df2.loc[(df2['Cliente_Trabajo'].str.contains('SEGUROS') | df2['Cliente_Trabajo'].str.contains('SEGURO') | (df2['Cliente_Trabajo'] == 'GRUPO NACIONAL PROVINCIAL'), 'Clasificacion_Cliente')] = 'SEGUROS'
        QuitamosGarantia = df2.query("~(Clasificacion_Cliente == ['GARANTIA'])").copy()
        TomamosGarantia = df2.query("Clasificacion_Cliente == ['GARANTIA']").copy()
        TomamosGarantia['Estado_Reclamo'] = TomamosGarantia.apply(self.SinTramitar, 1, **('axis',))
        QuitamosGarantia.loc[(QuitamosGarantia['Tipo_Servicio'].str.contains('Rescate Externo'), 'Clasificacion_Cliente')] = 'RESCATES EXTERNOS'
        QuitamosGarantia.loc[(QuitamosGarantia['Tipo_Servicio'].str.contains('Rescate Avalado'), 'Clasificacion_Cliente')] = 'RESCATES AVALADOS'
        QuitamosGarantia.loc[(QuitamosGarantia['Tipo_Servicio'].str.contains('Taller Móvil'), 'Clasificacion_Cliente')] = 'TALLER MOVIL'
        claficicacion_tipo_servicio = pd.concat([
            QuitamosGarantia,
            TomamosGarantia], 'inner', **('join',))
        NumOrden = 'OS' + claficicacion_tipo_servicio['Número_Orden'].map(str)
        Unidad = 'UN-' + claficicacion_tipo_servicio['Unidad'].map(str)
        claficicacion_tipo_servicio['Número_Orden'] = NumOrden
        claficicacion_tipo_servicio['Unidad'] = Unidad
        SinTramitar = claficicacion_tipo_servicio.query("Clasificacion_Cliente == ['GARANTIA'] and Estado_Trabajo != ['Cancelado', 'Facturado'] and Estado_Reclamo.isna()").copy()
        SinTramitar['Estado_Trabajo'] = 'Sin Tramitar'
        Tramitadas = claficicacion_tipo_servicio.query("~(Clasificacion_Cliente == ['GARANTIA'] and Estado_Trabajo != ['Cancelado', 'Facturado'] and Estado_Reclamo.isna())")
        Completo = pd.concat([
            SinTramitar,
            Tramitadas], 'inner', **('join',))
        for i in Completo:
            if 'fecha' in i.lower():
                Completo[i] = pd.to_datetime(Completo[i], 'coerce', **('errors',))
                continue
        Antiguedad = Variables().fecha_hoy - Completo['Fecha_Trabajo']
        Completo.insert(3, 'Antigüedad', Antiguedad, False, **('loc', 'column', 'value', 'allow_duplicates'))
        Completo['Antigüedad'] = pd.to_numeric(Completo['Antigüedad'].dt.days, 'integer', **('downcast',))
        for col_fecha in Completo:
            if 'fecha' in col_fecha.lower():
                
                try:
                    Completo[col_fecha] = Completo[col_fecha].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    Completo.columns = Completo.columns.str.replace('_', ' ')
                    columnas_bol = Completo.select_dtypes(bool, **('include',)).columns.tolist()
                    Completo[columnas_bol] = Completo[columnas_bol].astype(str)
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                        Completo.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                        return None
                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                    return None


    
    def SinTramitar(self, row):
        if row['Clasificacion_Cliente'] == 'GARANTIA' and row['Estado_Trabajo'] not in ('Cancelado', 'Facturado') and pd.isna(row['Estado_Reclamo']):
            return 'Sin Tramitar'
        return None['Estado_Reclamo']

    __classcell__ = None

