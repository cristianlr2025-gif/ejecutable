# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/Trabajos_Por_Estado.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from globalModulesShare.ContenedorVariables import Variables

class TrabajosPorEstado(Variables):
    
    def __init__(self):
        exceptoKenworth = [
            'KENWORTH MEXICANA',
            'KENWORTH DEL ESTE']
        registros_excluir = [
            'KENWORTH',
            'PACCAR PARTS MEXICO',
            'ALESSO',
            'PACCAR FINANCIAL MEXICO',
            'PACLEASE MEXICANA']
        registroos_tallerMovil = [
            'TM',
            'Taller Movil']
        registroos_exceptoTipoServicio = [
            'Rescate Avalado',
            'Rescate Carretero',
            'TM',
            'Taller Movil']
        excepto_estadoTrabajo = [
            'Facturado',
            'Cancelado']
        self.nombre_doc = 'TER.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df1 = df.copy()
        df1 = df1.rename({
            'Fecha Trabajo': 'FT',
            'Cliente Trabajo': 'Cliente',
            'Número Orden': 'NO',
            'Unidad': 'U',
            'Estado Trabajo': 'ET',
            'Estado Reclamo': 'ER' }, **('columns',))
        df1 = df1.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df1.insert(19, 'Número Orden', 'OS' + df1['NO'].map(str), False, **('loc', 'column', 'value', 'allow_duplicates'))
        df1.insert(23, 'Unidad', 'UN-' + df1['U'].map(str), False, **('loc', 'column', 'value', 'allow_duplicates'))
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
        df_filtro_estadoTrabajo_conDatos = df_soloGarantia.query("~ET.str.contains('|'.join(@excepto_estadoTrabajo))", {
            'excepto_estadoTrabajo': excepto_estadoTrabajo }, **('local_dict',))
        df_filtro_estadoTrabajo_excepto = df_soloGarantia.query("ET.str.contains('|'.join(@excepto_estadoTrabajo))", {
            'excepto_estadoTrabajo': excepto_estadoTrabajo }, **('local_dict',))
        df_filtro_estadoReclamo_Vacias = df_filtro_estadoTrabajo_conDatos.query('ER.isna()').copy()
        df_filtro_estadoReclamo_noVacias = df_filtro_estadoTrabajo_conDatos.query('ER.notna()')
        df_filtro_estadoReclamo_Vacias['ER'] = 'Sin Tramitar'
        df_Estado_ReclamoCompleto = pd.concat([
            df_filtro_estadoReclamo_Vacias,
            df_filtro_estadoReclamo_noVacias], 'inner', **('join',))
        df_Estado_Trabajo_GarantiaFiltrada = pd.concat([
            df_Estado_ReclamoCompleto,
            df_filtro_estadoTrabajo_excepto], 'inner', **('join',))
        df_clasificadoPorTiposervicio = pd.concat([
            df_Estado_Trabajo_GarantiaFiltrada,
            df_rescateAvalado,
            df_rescateCarretero,
            df_tallerMovil,
            df_noClasificadosTipoServicio], 'inner', **('join',))
        df_clasificadoPorTiposervicio.insert(3, 'Hoy', Variables().fechaInsertar, False, **('loc', 'column', 'value', 'allow_duplicates'))
        df_clasificadoPorTiposervicio['FT'] = pd.to_datetime(df_clasificadoPorTiposervicio.FT, '%d/%m/%Y', **('format',))
        df_clasificadoPorTiposervicio['Hoy'] = pd.to_datetime(df_clasificadoPorTiposervicio.Hoy, '%d/%m/%Y', **('format',))
        df_clasificadoPorTiposervicio.insert(4, 'Antigüedad', df_clasificadoPorTiposervicio['Hoy'] - df_clasificadoPorTiposervicio['FT'], False, **('loc', 'column', 'value', 'allow_duplicates'))
        df_clasificadoPorTiposervicio['Antigüedad'] = pd.to_numeric(df_clasificadoPorTiposervicio['Antigüedad'].dt.days, 'integer', **('downcast',))
        df_clasificadoPorTiposervicio.drop([
            'Hoy',
            'NO',
            'U'], 1, True, **('axis', 'inplace'))
        df_clasificadoPorTiposervicio = df_clasificadoPorTiposervicio.rename({
            'FT': 'Fecha Trabajo',
            'Cliente': 'Cliente Trabajo',
            'CL': 'Clasificacion Cliente',
            'ET': 'Estado Trabajo',
            'ER': 'Estado Reclamo',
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
                    if os.path.basename(Variables().comprobar_reporte_documento_rutas(self.nombre_doc)).split('.')[1] == self.nombre_doc.split('.')[1]:
                        df_clasificadoPorTiposervicio.to_excel(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), False, **('index',))
                        return None
                    None.to_csv(Variables().comprobar_reporte_documento_rutas(self.nombre_doc), 'utf-8', False, **('encoding', 'index'))
                    return None



