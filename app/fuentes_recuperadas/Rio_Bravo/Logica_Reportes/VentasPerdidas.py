# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/VentasPerdidas.cpython-311.pyc (Python 3.11)

'''
DESARROLLADOR
LUIS A. PEREZ
'''
import traceback
import os
import pandas as pd
from globalModulesShare.ContenedorVariables import Variables
from globalModulesShare.ConcesionariosModel import Concesionarios
import xlrd
import locale
from time import sleep

class VentasPerdidas(Variables):
    
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioRioBravo
        self.variables = Variables()
        self.df_final = pd.DataFrame()
        self.documentos_ventasperdidas_sucursal = [
            {
                'archivo': 'VPNLM.xls',
                'sucursal': 'NUEVO LAREDO (MATRIZ)' },
            {
                'archivo': 'VPR.xls',
                'sucursal': 'REYNOSA' },
            {
                'archivo': 'VPM.xls',
                'sucursal': 'MATAMOROS' },
            {
                'archivo': 'VPPN.xls',
                'sucursal': 'PIEDRAS NEGRAS' },
            {
                'archivo': 'VPNLA.xls',
                'sucursal': 'NUEVO LAREDO (AEROPUERTO)' },
            {
                'archivo': 'VPPR.xls',
                'sucursal': 'POZA RICA' },
            {
                'archivo': 'VPVH.xls',
                'sucursal': 'VALLE HERMOSO' },
            {
                'archivo': 'VPTRPN.xls',
                'sucursal': 'TRP NAVA' },
            {
                'archivo': 'VPTRPR.xls',
                'sucursal': 'TRP REYNOSA' },
            {
                'archivo': 'VPTRPNL.xls',
                'sucursal': 'TRP NUEVO LAREDO' },
            {
                'archivo': 'VPTRPA.xls',
                'sucursal': 'TRP ACUÑA' }]
        self.ruta_ventasperdidas = None
        self.ruta_base = self.variables.ruta_Trabajos_kwrb

    
    def venta_perdida_nuevo_laredo_matriz(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPNLM.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_reynosa(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPR.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_matamoros(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPM.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_piedras_negras(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPPN.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_nuevo_laredo_aeropuerto(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPNLA.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_poza_rica(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPPR.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_valle_hermoso(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPVH.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_trp_nava(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPTRPN.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_trp_reynosa(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPTRPR.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_trp_nuevo_laredo(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPTRPNL.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def venta_perdida_trp_acuña(self):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = 'VPTRPA.xls'
        self.comprobar_documento(documento)
        self.guardar_todo()

    
    def proceso(self, nombre_documento):
        pass
    # WARNING: Decompyle incomplete

    
    def comprobar_documento(self, documento):
        ruta_completa = os.path.join(self.ruta_base, documento)
        if not os.path.exists(ruta_completa):
            print(f'''El documento {documento} no existe''')
            return None
        (df, es_fila_en_cero) = None.proceso(documento)
    # WARNING: Decompyle incomplete

    
    def comprobar_existencia_ventasperdidas(self):
        self.df_final = None
        for archivo in os.listdir(self.variables.ruta_exitosos_kwrb):
            if 'ventasperdidas' in archivo:
                self.ruta_ventasperdidas = os.path.join(self.variables.ruta_exitosos_kwrb, archivo)
            if self.ruta_ventasperdidas and os.path.exists(self.ruta_ventasperdidas):
                self.df_final = pd.read_excel(self.ruta_ventasperdidas)
                print('Archivo encontrado y abierto')
            else:
                df_filas_cero = []
                for item in self.documentos_ventasperdidas_sucursal:
                    sucursal = item['sucursal']
                    fila = self.creacion_filas_en_cero(documento_con_contenido = False, sucursal = sucursal)
                    df_filas_cero.append(fila)
                    self.df_final = pd.concat(df_filas_cero, ignore_index = True)
                    print('Se crearon filas en cero para todas las sucursales')
                    return None

    
    def creacion_filas_en_cero(self, documento_con_contenido, sucursal, refacciones = (None,)):
        pass
    # WARNING: Decompyle incomplete

    
    def guardar_todo(self):
        if not self.df_final.empty:
            self.variables.guardar_xls('ventasperdidas', self.df_final, self.concesionario)
            print('Archivo final de ventas perdidas guardado correctamente.')
            return None
        None('No hay datos para guardar.')


