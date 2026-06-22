# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class CYFCAnalisis:
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        
    def obtener_ruta_archivo(self, nombre_doc):
        ruta_documento = os.path.join(self.variables.ruta_Trabajos_kwe, nombre_doc)
        
        if os.path.exists(ruta_documento):
            return ruta_documento
        else:
            return None
    def reporte_cyf_final(self, nombre_archivo = None, df = None):
        nombre_doc = nombre_archivo
        if df is None:
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica(path = path,  nombre_archivo= nombre_doc, df = None)
        else:
            self.logica(path = None,  nombre_archivo= nombre_doc, df = df)
            
    def reporte_cyf_mensual(self, nombre_archivo = None, df = None):
        nombre_doc = nombre_archivo
        if df is None:
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica(path = path,  nombre_archivo= nombre_doc, df = None)
        else:
            self.logica(path = None,  nombre_archivo= nombre_doc, df = df)
            
    def logica(self, path=None, nombre_archivo = None, df=None):
        if df is None:
            try:
                df = pd.read_excel(path, sheet_name="Hoja2")
            except:
                df = pd.read_excel(path, sheet_name=0)
        else:
            df = df
        
        df = df.replace(to_replace = ";", value = "_", regex = True)
        
        df_filtrado = df[df['Concepto'].fillna('').str.strip() != ''].copy()
        
        df_filtrado["Clave"] = df_filtrado["Concepto"].str.split(" ").str[0]
        columnas = ["Concepto", "Clave", "Periodo", "Ejercicio", "Sucursal", "Total Saldo Inicial", "Total Cargos", "Total Abonos", "Total Saldo Final"]
        df_filtrado = df_filtrado[columnas]
        df_filtrado["Mes"] = self.variables.nombre_mes()
        df_filtrado["Año"] = self.variables.date_movement_config_document().year
        df_filtrado["Número_de_mes"] = self.variables.date_movement_config_document().month
        df_filtrado["Fecha_Completa_Textual"] = self.variables.fecha_completa_texto()
        nombre_final = nombre_archivo
        self.variables.guardar_datos_dataframe(nombre_final, df_filtrado, self.concesionario)
        
class CFDIs:
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        
    def reporteCFDsMensual(self, nombre_archivo = None, df = None):
        nombreDocumento = nombre_archivo
        if df is None:
            ruta =self.variables.obtenerRutaDocumento(
                rutaBase=self.variables.ruta_Trabajos_kwe,
                nombreDocumento=nombreDocumento
            )
            if not os.path.exists(ruta):
                return
            self.logicaCFDIs(ruta = ruta, nombre_archivo = nombreDocumento, df = None)
        else:
            self.logicaCFDIs(ruta = None, nombre_archivo = nombreDocumento, df = df)
    
    def reporteCFDsCierre(self, nombre_archivo = None, df = None):
        nombreDocumento = nombre_archivo
        if df is None:
            ruta =self.variables.obtenerRutaDocumento(
                rutaBase=self.variables.ruta_Trabajos_kwe,
                nombreDocumento=nombreDocumento
            )
            if not os.path.exists(ruta):
                return
            self.logicaCFDIs(ruta = ruta, nombre_archivo = nombreDocumento, df = None)
        else:
            self.logicaCFDIs(ruta = None, nombre_archivo = nombreDocumento, df = df)
        
    def logicaCFDIs(self, ruta, nombre_archivo = None, df = None):
        if df is None:
            try:
                documento = pd.read_excel(ruta)
            except:
                return
        else:
            documento = df
        documento.columns = documento.columns.str.lower()
        documento.drop(["cadenaoriginal", "nombrearchivoxml", "fechatimbrado"], axis=1, inplace=True)
        filtro = documento['serie'].str.startswith('A', na=False) & documento['serie'].str.endswith('R', na=False)
        documento = documento[filtro]
        for column_name in documento.columns:
            if "fecha" in column_name.lower():
                documento = self.variables.global_date_format_america(documento, column_name)
                documento = self.variables.global_date_format_dmy_mexican(documento, column_name)
            else:
                pass
        columnas_booleanas = documento.select_dtypes(include=bool).columns.to_list()
        documento[columnas_booleanas] = documento[columnas_booleanas].astype(str)
        documento["Mes"] = self.variables.nombre_mes()
        documento["Año"] = self.variables.date_movement_config_document().year
        documento["Año"] = documento["Año"].astype(object)
        documento.columns = documento.columns.str.upper()
        print(f'tipos de datos de columnas: {documento.dtypes}')
        nombre_final = nombre_archivo
        self.variables.guardar_xls(nombre_final, documento, self.concesionario)