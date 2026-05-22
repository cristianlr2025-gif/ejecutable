# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class BalanzaCompleta:
    def __init__(self):
        super().__init__()
        self.variables = Variables()
        self.concesionario = Concesionarios().concesionarioEste
    def obtener_ruta_archivo(self, nombre_doc):
        ruta_documento = os.path.join(self.variables.ruta_Trabajos_kwe, nombre_doc)
        
        if os.path.exists(ruta_documento):
            return ruta_documento
        else:
            return None
            
    def balanza_completa_cierre(self, nombre_archivo = None, df = None):
        nombre_doc = nombre_archivo
        if df is None:
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica(path=path, nombre_archivo=nombre_doc, df = None)
        else:
            self.logica(path=None, nombre_archivo=nombre_doc, df = df)
    
    def balanza_completa_mensual(self, nombre_archivo = None, df = None):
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
                documento = pd.read_excel(path, sheet_name='Hoja2')
            except:
                documento = pd.read_excel(path, sheet_name=0)
        else:
            documento = df
        documento = documento.replace(to_replace=';', value='-', regex=True)
        documento["Mes"] = self.variables.nombre_mes()
        documento["Prog"] = self.variables.date_movement_config_document().month
        documento["Año"] = self.variables.date_movement_config_document().year
        documento["Resultado"] = 0.0
        prefijos = documento["Cuenta"].str.split("-").str[0]
        documento["Prefijo_Cuenta"] = pd.to_numeric(prefijos, errors='coerce')
        
        cuentas_abonos_menos_cargos = [4000, 7500, 8500, 8600]
        filtros_abonos_menos_cargos = documento["Prefijo_Cuenta"].isin(cuentas_abonos_menos_cargos)
        documento.loc[filtros_abonos_menos_cargos, "Resultado"] = documento["Abonos"] - documento["Cargos"]
        
        cuentas_cargos_menos_abonos = [4500, 5000, 6000, 8000, 7000, 9000, 9500, 9600, 9001]
        filtros_cargos_menos_abonos = documento["Cuenta"].isin(cuentas_cargos_menos_abonos)
        documento.loc[filtros_cargos_menos_abonos, "Resultado"] = documento["Cargos"] - documento["Abonos"]
        
        documento.loc[
            (documento["Prefijo_Cuenta"] >= 1000) & (documento["Prefijo_Cuenta"] < 2000),
            "Resultado"
        ] = documento["SaldoFinalDeudor"] - documento["SaldoFinalAcreedor"]
        
        documento.loc[
            (documento["Prefijo_Cuenta"] >= 2000) & (documento["Prefijo_Cuenta"] < 4000),
            "Resultado"
        ] = documento["SaldoFinalAcreedor"] - documento["SaldoFinalDeudor"]
        
        columnas_bol=documento.select_dtypes(include=bool).columns.tolist()
        documento[columnas_bol] = documento[columnas_bol].astype(str)
        
        documento.drop(['Prefijo_Cuenta'], axis=1, inplace=True)
        nombre_final = nombre_archivo
        self.variables.guardar_datos_dataframe(nombre_final, documento, self.concesionario)