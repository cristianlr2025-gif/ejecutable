# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/Ordenes_Servicio.cpython-310.pyc (Python 3.10)

from decimal import Decimal
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
import os
import pandas as pd
from datetime import *
import numpy as np
from globalModulesShare.ContenedorVariables import Variables

class OrdenesServicio(Variables):
    
    def __init__(self):
        exceptoKenworth = [
            'KENWORTH MEXICANA',
            'KENWORTH DEL ESTE']
        registroos_tallerMovil = [
            'TM',
            'Taller Movil']
        registroos_exceptoTipoServicio = [
            'Rescate Avalado',
            'Rescate Carretero',
            'TM',
            'Taller Movil']
        registros_excluir = [
            'KENWORTH',
            'PACCAR PARTS MEXICO',
            'ALESSO',
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA']
        self.nombre_doc = 'OSR.xlsx'
        self.nombre_doc1 = 'OSR1.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df1 = df.copy()
        df1 = df1.rename({
            'Número Orden': 'num',
            'Unidad': 'UNI' }, **('columns',))
        df1.insert(0, 'OS', 'OS', False, **('loc', 'column', 'value', 'allow_duplicates'))
        df1.insert(2, 'Num Orden', df1['OS'].map(str) + '' + df1['num'].map(str), False, **('loc', 'column', 'value', 'allow_duplicates'))
        df1.insert(3, 'UN', 'UN-', False, **('loc', 'column', 'value', 'allow_duplicates'))
        df1.insert(5, 'Unidad', df1['UN'].map(str) + '' + df1['UNI'].map(str), True, **('loc', 'column', 'value', 'allow_duplicates'))
        df1.drop([
            'OS',
            'num',
            'UN',
            'UNI'], 1, True, **('axis', 'inplace'))
        df1.insert(5, 'Clasificacion Cliente', 'CLIENTES GENERALES', False, **('loc', 'column', 'value', 'allow_duplicates'))
        kenworths_concesionarios = df1.query("Cliente.str.contains('KENWORTH') and not Cliente.str.contains('|'.join(@exceptoKenworth))", {
            'exceptoKenworth': exceptoKenworth }, **('local_dict',)).copy()
        kenworths_concesionarios['Clasificacion Cliente'] = 'CONCESIONARIOS'
        garantia = df1.query("Cliente == ['KENWORTH MEXICANA', 'ALESSO', 'PACCAR PARTS MEXICO']").copy()
        garantia['Clasificacion Cliente'] = 'GARANTIA'
        plm = df1.query("Cliente == ['PACCAR FINANCIAL MEXICO', 'PACLEASE MEXICANA']").copy()
        plm['Clasificacion Cliente'] = 'PLM'
        ci = df1.query("Cliente == ['KENWORTH DEL ESTE']").copy()
        ci['Clasificacion Cliente'] = 'CI'
        clientesGenerales = df1.query("~Cliente.str.contains('|'.join(@registros_excluir))", {
            'registros_excluir': registros_excluir }, **('local_dict',)).copy()
        clientesGenerales['Clasificacion Cliente'] = 'CLIENTES GENERALES'
        df_clasificado_cliente = pd.concat([
            kenworths_concesionarios,
            garantia,
            plm,
            ci,
            clientesGenerales], 'inner', **('join',)).copy()
        df_clasificado_cliente = df_clasificado_cliente.rename({
            'Clasificacion Cliente': 'CL',
            'Tipo Servicio': 'Tipop' }, **('columns',))
        df_exceptoGarantia = df_clasificado_cliente.query("CL != ['GARANTIA']")
        df_soloGarantia = df_clasificado_cliente.query("CL == ['GARANTIA']")
        df_rescateAvalado = df_exceptoGarantia.query("Tipop == ['Rescate Avalado']").copy()
        df_rescateAvalado['CL'] = 'RESCATES AVALADOS'
        df_rescateCarretero = df_exceptoGarantia.query("Tipop == ['Rescate Carretero']").copy()
        df_rescateCarretero['CL'] = 'RESCATES CARRETEROS'
        df_tallerMovil = df_exceptoGarantia.query("Tipop.str.contains('|'.join(@registroos_tallerMovil))", {
            'registroos_tallerMovil': registroos_tallerMovil }, **('local_dict',)).copy()
        df_tallerMovil['CL'] = 'TALLER MOVIL'
        df_noClasificadosTipoServicio = df_exceptoGarantia.query("~Tipop.str.contains('|'.join(@registroos_exceptoTipoServicio))", {
            'registroos_exceptoTipoServicio': registroos_exceptoTipoServicio }, **('local_dict',))
        df_clasificadoPorTiposervicio = pd.concat([
            df_soloGarantia,
            df_rescateAvalado,
            df_rescateCarretero,
            df_tallerMovil,
            df_noClasificadosTipoServicio], 'inner', **('join',))
        df_clasificadoPorTiposervicio.insert(6, 'Clasificacion Venta', df_clasificadoPorTiposervicio['CL'], False, **('allow_duplicates',))
        columna = df_clasificadoPorTiposervicio.pop('Subtotal Ref Sin Facturar')
        df_clasificadoPorTiposervicio.insert(21, 'Subtotal Ref Sin Facturar', columna)
        total_os_pde_fact = df[[
            'MO',
            'CM',
            'TOT',
            'Subtotal Ref Sin Facturar']].sum(1, **('axis',))
        print(total_os_pde_fact.sum())
        df_clasificadoPorTiposervicio.insert(25, 'Total OS Pde Fact', total_os_pde_fact, False, **('loc', 'column', 'value', 'allow_duplicates'))
        df_clasificadoPorTiposervicio['Total OS Pde Fact'] = df_clasificadoPorTiposervicio['Total OS Pde Fact'].apply((lambda x: '{:.2f}'.format(x)))
        df_clasificadoPorTiposervicio['Total OS Pde Fact'] = df_clasificadoPorTiposervicio['Total OS Pde Fact'].astype(float).fillna(0)
        df_clasificadoPorTiposervicio = df_clasificadoPorTiposervicio.rename({
            'CL': 'Clasificacion Cliente',
            'Tipop': 'Tipo Servicio' }, **('columns',))
        for column_title in df_clasificadoPorTiposervicio:
            if 'Fecha' in column_title:
                
                try:
                    df_clasificadoPorTiposervicio[column_title] = df_clasificadoPorTiposervicio[column_title].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    columnas_bol = df_clasificadoPorTiposervicio.select_dtypes(bool, **('include',)).columns.tolist()
                    df_clasificadoPorTiposervicio[columnas_bol] = df_clasificadoPorTiposervicio[columnas_bol].astype(str)
                    ultima_columna = df_clasificadoPorTiposervicio.columns.get_loc('Estado Orden Global')
                    df_clasificadoPorTiposervicio = df_clasificadoPorTiposervicio.iloc[(:, :ultima_columna + 1)]
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                        df_clasificadoPorTiposervicio.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                        return None
                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                    return None



