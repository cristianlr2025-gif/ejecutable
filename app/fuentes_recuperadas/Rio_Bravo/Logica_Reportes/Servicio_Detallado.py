# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/Servicio_Detallado.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from globalModulesShare.ContenedorVariables import Variables

class ServioDetallado(Variables):
    
    def __init__(self):
        self.nombre_doc = 'SDR.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        array_columns = [
            'ObjRefacc',
            'ObjUBTRef',
            'ObjMO',
            'ObjUTBMO',
            'Clasificacion Cliente']
        x = 3
        for i in array_columns:
            if x <= 6:
                df.insert(x, i, 0, False, **('loc', 'column', 'value', 'allow_duplicates'))
            else:
                df.insert(x, i, 'CLIENTES GENERALES', False, **('loc', 'column', 'value', 'allow_duplicates'))
            x = x + 1
        array_columns2 = [
            'DepaVenta',
            'Depa']
        y = 22
        for i in array_columns2:
            df.insert(y, i, '', False, **('loc', 'column', 'value', 'allow_duplicates'))
            y = y + 1
        n = df['Cliente'].isnull()
        ci = df[n].copy()
        ci['Clasificacion Cliente'] = ci['Clasificacion Cliente'].replace('CLIENTES GENERALES', 'CI')
        df.drop(df[df['Cliente'].isnull()].index, True, **('inplace',))
        n = df[df.Cliente.str.contains('KENWORTH')]
        concesionarios = n[n['Cliente'] != 'KENWORTH MEXICANA'].copy()
        concesionarios['Clasificacion Cliente'] = concesionarios['Clasificacion Cliente'].replace('CLIENTES GENERALES', 'CONCESIONARIOS')
        n = df['Cliente'] == 'KENWORTH MEXICANA'
        kenworth_m = df[n].copy()
        n = df['Cliente'] == 'ALESSO'
        alesso = df[n].copy()
        n = df['Cliente'] == 'PACCAR PARTS MEXICO'
        pcm = df[n].copy()
        garantia = pd.concat([
            kenworth_m,
            alesso,
            pcm], 'inner', **('join',))
        garantia['Clasificacion Cliente'] = garantia['Clasificacion Cliente'].replace('CLIENTES GENERALES', 'GARANTIA')
        n = df['Cliente'] == 'PACCAR FINANCIAL MEXICO'
        pfm = df[n].copy()
        n = df['Cliente'] == 'PACLEASE MEXICANA'
        paclease = df[n].copy()
        plm = pd.concat([
            pfm,
            paclease], 'inner', **('join',))
        plm['Clasificacion Cliente'] = plm['Clasificacion Cliente'].replace('CLIENTES GENERALES', 'PLM')
        arr = [
            'KENWORTH',
            'PACCAR PARTS MEXICO',
            'ALESSO',
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA']
        clientes_generales = df[~df.Cliente.str.contains('|'.join(arr))].copy()
        df2 = pd.concat([
            ci,
            concesionarios,
            garantia,
            plm,
            clientes_generales], 'inner', **('join',))
        n = df2['Sucursal'] == 'REYNOSA'
        reynosa = df2[n].copy()
        reynosa['DepaVenta'] = 'Servicio'
        reynosa['Depa'] = 'Servicio Reynosa'
        n = df2['Sucursal'] == 'NUEVO LAREDO (AEROPUERTO)'
        nla = df2[n].copy()
        nla['DepaVenta'] = 'Servicio'
        nla['Depa'] = 'Servicio NL Aereopuerto'
        n = df2['Sucursal'] == 'NUEVO LAREDO (MATRIZ)'
        nlm = df2[n].copy()
        nlm['DepaVenta'] = 'Servicio'
        nlm['Depa'] = 'Servicio NL Matriz'
        n = df2['Sucursal'] == 'PIEDRAS NEGRAS'
        pn = df2[n].copy()
        pn['DepaVenta'] = 'Servicio'
        pn['Depa'] = 'Servicio Piedras Negras'
        n = df2['Sucursal'] == 'MATAMOROS'
        mata = df2[n].copy()
        mata['DepaVenta'] = 'Servicio'
        mata['Depa'] = 'Servicio Matamoros'
        n = df2['Sucursal'] == 'POZA RICA'
        PozaR = df2[n].copy()
        PozaR['DepaVenta'] = 'Servicio'
        PozaR['Depa'] = 'Servicio Poza Rica'
        dfServicio = pd.concat([
            reynosa,
            nla,
            nlm,
            pn,
            mata,
            PozaR], 'inner', **('join',))
        dfServicio = dfServicio.rename({
            'Tipo Servicio': 'Tipop',
            'Número Orden': 'NO',
            'Unidad': 'U' }, **('columns',))
        a = [
            'TM',
            'Taller Movil']
        TM = dfServicio[dfServicio.Tipop.str.contains('|'.join(a), False, **('na',))].copy()
        n = TM['Sucursal'] == 'REYNOSA'
        tm_reynosa = TM[n].copy()
        tm_reynosa['DepaVenta'] = 'Taller Movil'
        tm_reynosa['Depa'] = 'TM Reynosa'
        n = TM['Sucursal'] == 'NUEVO LAREDO (AEROPUERTO)'
        tm_aeropuerto = TM[n].copy()
        tm_aeropuerto['DepaVenta'] = 'Taller Movil'
        tm_aeropuerto['Depa'] = 'TM NL Aereopuerto'
        n = TM['Sucursal'] == 'MATAMOROS'
        tm_mata = TM[n].copy()
        tm_mata['DepaVenta'] = 'Taller Movil'
        tm_mata['Depa'] = 'TM Matamoros'
        n = TM['Sucursal'] == 'NUEVO LAREDO (MATRIZ)'
        tm_nlm = TM[n].copy()
        tm_nlm['DepaVenta'] = 'Taller Movil'
        tm_nlm['Depa'] = 'TM NL Matriz'
        df_tm = pd.concat([
            tm_reynosa,
            tm_aeropuerto,
            tm_mata,
            tm_nlm], 'inner', **('join',)).copy()
        df_Ser = dfServicio[~dfServicio.Tipop.str.contains('|'.join(a), False, **('na',))].copy()
        df_Final = pd.concat([
            df_tm,
            df_Ser], 'inner', **('join',)).copy()
        df_Final = df_Final.rename({
            'Tipop': 'Tipo Servicio' }, **('columns',))
        df_Final.insert(10, 'Fecha Movimiento', Variables().date_movement_config_document(), False, **('loc', 'column', 'value', 'allow_duplicates'))
        for column_title in df_Final:
            if 'Fecha' in column_title:
                
                try:
                    df_Final[column_title] = df_Final[column_title].dt.strftime('%d/%m/%Y')
                finally:
                    continue
                    continue
                    continue
                    df_Final.insert(25, 'Número Orden', 'OS' + df_Final['NO'].map(str).str.split('.').str[0], False, **('loc', 'column', 'value', 'allow_duplicates'))
                    df_Final.insert(28, 'Unidad', 'UN-' + df_Final['U'].map(str).str.split('.').str[0], False, **('loc', 'column', 'value', 'allow_duplicates'))
                    df_Final['Dias Laborales'] = ''
                    df_Final.loc[(df_Final['DepaVenta'] == 'Taller Movil', 'Area')] = 'MO Taller Movil'
                    df_Final.loc[(df_Final['DepaVenta'] == 'Servicio', 'Area')] = 'MO Servicio'
                    df_Final.drop([
                        'Hora Docto.',
                        'NO',
                        'U',
                        'Fecha Cancelación',
                        'Id. Paquete',
                        'Paquete',
                        'Descripción Paquete',
                        'Cantidad Paquete',
                        'Subtotal Paquete',
                        'Saldo'], 1, True, **('axis', 'inplace'))
                    columnas_bol = df_Final.select_dtypes(bool, **('include',)).columns.tolist()
                    df_Final[columnas_bol] = df_Final[columnas_bol].astype(str)
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                        df_Final.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                        return None
                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                    return None



