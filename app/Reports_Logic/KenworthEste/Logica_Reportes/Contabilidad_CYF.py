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
    def reporte_cyf_final(self):
        nombre_doc = 'CYFC.xlsx'
        path = self.obtener_ruta_archivo(nombre_doc)
        
        if path:
            self.logica(path)
            
    def reporte_cyf_mensual(self):
        nombre_doc = 'CYFCM.xlsx'
        path = self.obtener_ruta_archivo(nombre_doc)
        
        if path:
            self.logica(path)
            
    def logica(self, path=None):
        if path is None:
            return
        df = pd.read_excel(path, sheet_name="Hoja2")
        
        df = df.replace(to_replace = ";", value = "_", regex = True)
        
        df_filtrado = df[df['Concepto'].fillna('').str.strip() != ''].copy()
        
        df_filtrado["Clave"] = df_filtrado["Concepto"].str.split(" ").str[0]
        columnas = ["Concepto", "Clave", "Periodo", "Ejercicio", "Sucursal", "Total Saldo Inicial", "Total Cargos", "Total Abonos", "Total Saldo Final"]
        df_filtrado = df_filtrado[columnas]
        df_filtrado["Mes"] = self.variables.nombre_mes()
        df_filtrado["Año"] = self.variables.date_movement_config_document().year
        df_filtrado["Número_de_mes"] = self.variables.date_movement_config_document().month
        df_filtrado["Fecha_Completa_Textual"] = self.variables.fecha_completa_texto()
        nombre_final = os.path.basename(path)
        self.variables.guardar_datos_dataframe(nombre_final, df_filtrado, self.concesionario)
        
class CFDIs:
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        
    def reporteCFDsMensual(self):
        nombreDocumento = "CFDISM.xls"
        ruta =self.variables.obtenerRutaDocumento(
            rutaBase=self.variables.ruta_Trabajos_kwe,
            nombreDocumento=nombreDocumento
        )
        if not os.path.exists(ruta):
            return
        self.logicaCFDIs(ruta)
    
    def reporteCFDsCierre(self):
        nombreDocumento = "CFDIS.xls"
        ruta =self.variables.obtenerRutaDocumento(
            rutaBase=self.variables.ruta_Trabajos_kwe,
            nombreDocumento=nombreDocumento
        )
        if not os.path.exists(ruta):
            return
        self.logicaCFDIs(ruta)
        
    def logicaCFDIs(self, ruta):
        documento = pd.read_excel(ruta)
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
        nombre_final = os.path.basename(ruta)
        self.variables.guardar_xls(nombre_final, documento, self.concesionario)