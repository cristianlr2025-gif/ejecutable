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
        
    def cartera_clientes_cierre(self):
        nombre_doc = 'CCC.xlsx'
        
        path = self.obtener_ruta_archivo(nombre_doc)
        
        if path:
            self.logica(path)
    
    def cartera_clientes_mensual(self):
        nombre_doc = 'CCCM.xlsx'
        
        path = self.obtener_ruta_archivo(nombre_doc)
        
        if path:
            self.logica(path)
            
    def logica(self, path=None):
        if path is None:
            return
        
        df = pd.read_excel(path, sheet_name="Hoja2")
        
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
        df.drop(["Órdenes Servicio"], axis=1, inplace=True)
        columnas_bol=df.select_dtypes(include=bool).columns.tolist()
        df[columnas_bol] = df[columnas_bol].astype(str)
        
        self.nombre_final = os.path.basename(path)
        self.variables.guardar_datos_dataframe(self.nombre_final, df, self.concesionario)