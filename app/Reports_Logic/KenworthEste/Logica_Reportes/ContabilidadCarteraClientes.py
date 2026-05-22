# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class CarteraClientesContabilidad(Variables):
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        
    def obtener_ruta_archivo(self, nombre_doc):
        ruta_documento = os.path.join(self.variables.ruta_Trabajos_kwe, nombre_doc)
        
        if os.path.exists(ruta_documento):
            return ruta_documento
        else:
            return None
        
    def cartera_clientes_cierre(self, nombre_archivo = None, df = None):
        nombre_doc = nombre_archivo
        if df is None:
            path = self.obtener_ruta_archivo(nombre_doc)
            
            if path:
                self.logica(path = path, nombre_archivo=nombre_doc, df = None)
        else:
            self.logica(path = None, nombre_archivo=nombre_doc, df = df)
    
    def cartera_clientes_mensual(self, nombre_archivo = None, df = None):
        nombre_doc = nombre_archivo
        if df is None:
            path = self.obtener_ruta_archivo(nombre_doc)
            
            if path:
                self.logica(path=path, nombre_archivo=nombre_doc, df = None)
        else:
            self.logica(path=None, nombre_archivo=nombre_doc, df = df)
    
    def logica(self, path=None, nombre_archivo = None, df=None):
        if df is None:
            try:
                df = pd.read_excel(path, sheet_name="Hoja2")
            except:
                df = pd.read_excel(path, sheet_name=0)
        else:
            df = df
        
        df = df.replace(to_replace = ";", value = "_", regex = True)
        df.columns = df.columns.str.replace(" ", "_")
        
        for column_name in df.columns:
            if "fecha" in column_name.lower():
                df = self.variables.global_date_format_america(df, column_name)
                df = self.variables.global_date_format_dmy_mexican(df, column_name)
            else:
                pass
            
        df["Mes"] = self.variables.nombre_mes()
        df["Año"] = self.variables.date_movement_config_document().year
        df["Año"] = df["Año"].map(str)
        try:
            df.drop(["Órdenes Servicio"], axis=1, inplace=True)
        except:
            pass
        columnas_bol=df.select_dtypes(include=bool).columns.tolist()
        df[columnas_bol] = df[columnas_bol].astype(str)
        
        self.nombre_final = nombre_archivo
        self.variables.guardar_datos_dataframe(self.nombre_final, df, self.concesionario)