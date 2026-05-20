# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class AnexosYMovimientosContabilidadAnalisis:
    def __init__(self):
        self.variables = Variables()
        self.concesionario = Concesionarios().concesionarioEste
        
    def obtener_ruta_archivo(self, nombre_doc):
        ruta_documento = os.path.join(self.variables.ruta_Trabajos_kwe, nombre_doc)
        
        if os.path.exists(ruta_documento):
            return ruta_documento
        else:
            return None
        
    def caja_chica_funcion_cierre(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "FFC.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica(path)
        else:
            self.logica(archivo, df)
    
    def caja_chica_funcion_mensual(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "FFCM.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica(path)
        else:
            self.logica(archivo, df)
    
    def depositos_garantia_funcion_cierre(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "DGC.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica(path)
        else:
            self.logica(archivo, df)
    
    def depositos_garantia_funcion_mensual(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "DGCM.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica(path)
        else:
            self.logica(archivo, df)
    
    def anticipo_proveedores_funcion_cierre(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "APC.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica(path)
        else:
            self.logica(archivo, df)
    
    def anticipo_proveedores_funcion_mensual(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "APCM.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica(path)
        else:
            self.logica(archivo, df)
    
    def anexos_movimientos_comparativo_servicio(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "AMCS.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica_cuentas4000al8000(path)
        else:
            self.logica_cuentas4000al8000(archivo, df)
    
    def anexos_movimientos_comparativo_servicio_mensual(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "AMCSM.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica_cuentas4000al8000(path)
        else:
            self.logica_cuentas4000al8000(archivo, df)
    
    def servicio_kenmex(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "SMK.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica_servicio_mensual_kenmex(path)
        else:
            self.logica_servicio_mensual_kenmex(archivo, df)
    
    def servicio_kenmex_mensual(self, archivo = None, df = None):
        if archivo is None and df is None:
            nombre_doc = "SMKM.xlsx"
            path = self.obtener_ruta_archivo(nombre_doc)
            if path:
                self.logica_servicio_mensual_kenmex(path)
        else:
            self.logica_servicio_mensual_kenmex(archivo, df)
    
    def logica(self, path=None, df=None):
        if path is None and df is None:
            return
        
        if df is None:
            df = pd.read_excel(path, sheet_name='Hoja2', dtype={
                "Tipo": str,
            "Estado": str,
            "Referencia": str,
            "Referencia2": str,
            "Moneda": str,
            "FolioDocto": str,
            "UUID": str,
            "CtaOrdena": str,
            "Cargo": float,
            "Abono": float,
            "Saldo": float,
            "Cargo - Abono": float,
            "NumPoliza": "Int64"
        })
        
        df = df.replace(to_replace=';', value='-', regex=True)
        df["Mes"] = ""
        df["Año"] = ""
        df["Mes"] = df["Mes"].astype(object)
        df["Año"] = df["Año"].astype(object)
        
        df.loc[:, "Mes"] = self.variables.nombre_mes()
        anio_actual = str(self.variables.date_movement_config_document().year)
        df.loc[:, "Año"] = anio_actual
        
        columnas_bol=df.select_dtypes(include=bool).columns.tolist()
        df.loc[:,columnas_bol] = df[columnas_bol].astype(str)
        
        for column_name in df.columns:
            if "fecha" in column_name.lower():
                df = self.variables.global_date_format_america(df, column_name)
                df = self.variables.global_date_format_dmy_mexican(df, column_name)
        df.drop(["--", "Fecha"], axis=1, inplace=True)
        self.nombre_final = os.path.basename(path)
        self.variables.guardar_datos_dataframe(self.nombre_final, df, self.concesionario)
        
    def logica_cuentas4000al8000(self, path = None):
        if path is None:
            return
        
        documento = pd.read_excel(path, sheet_name='Hoja2')
        documento = documento.replace(to_replace=';', value='-', regex=True)
        documento["Mes"] = ""
        documento["Año"] = ""
        documento["Mes"] = documento["Mes"].astype(object)
        documento["Año"] = documento["Año"].astype(object)
        
        documento.loc[:, "Mes"] = self.variables.nombre_mes()
        anio_actual = str(self.variables.date_movement_config_document().year)
        documento.loc[:, "Año"] = anio_actual
        documento = documento.sort_values(by="Referencia")
        
        columnas_bol=documento.select_dtypes(include=bool).columns.tolist()
        documento[columnas_bol] = documento[columnas_bol].astype(str)
        
        for column_name in documento.columns:
            if "fecha" in column_name.lower():
                documento = self.variables.global_date_format_america(documento, column_name)
                documento = self.variables.global_date_format_dmy_mexican(documento, column_name)
        documento.drop(["--"], axis=1, inplace=True)
        self.nombre_final = os.path.basename(path)
        self.variables.guardar_datos_dataframe(self.nombre_final, documento, self.concesionario)
    
    def logica_servicio_mensual_kenmex(self, path = None):
        if path is None:
            return
        
        documento = pd.read_excel(path, sheet_name='Hoja2')
        documento = documento.replace(to_replace=';', value='-', regex=True)
        
        documento.loc[:, "Mes"] = self.variables.nombre_mes()
        anio_actual = str(self.variables.date_movement_config_document().year)
        documento.loc[:, "Año"] = anio_actual
        documento.loc[:, "Unidad"] = documento["Unidad"].astype(str)
        unidad = "UN-" + documento["Unidad"]
        documento.loc[:, "Unidad"] = unidad
        
        columnas_bol=documento.select_dtypes(include=bool).columns.tolist()
        documento[columnas_bol] = documento[columnas_bol].astype(str)
        
        for column_name in documento.columns:
            if "fecha" in column_name.lower():
                documento = self.variables.global_date_format_america(documento, column_name)
                documento = self.variables.global_date_format_dmy_mexican(documento, column_name)
        
        self.nombre_final = os.path.basename(path)
        self.variables.guardar_datos_dataframe(self.nombre_final, documento, self.concesionario)
        
        