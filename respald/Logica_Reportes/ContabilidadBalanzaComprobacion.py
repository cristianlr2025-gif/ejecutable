# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import traceback
import os
import pandas as pd
import re
import tkinter as tk
from tkinter import messagebox
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class ContabilidadBalanzaComprobacionAnalisis(Variables):
    def __init__(self):
        self.variables = Variables()
        self.concesionario = Concesionarios().concesionarioEste
        
    def obtener_ruta_archivo(self, nombre_doc):
        ruta_documento = os.path.join(self.variables.ruta_Trabajos_kwe, nombre_doc)
        
        if os.path.exists(ruta_documento):
            return ruta_documento
        else:
            return None
        
    def balanza_comprobacion_cierre(self):
        nombre_doc = 'BCC.xlsx'
        path = self.obtener_ruta_archivo(nombre_doc)
        
        if path:
            self.logica(path)
    
    def balanza_comprobacion_Mensual(self):
        nombre_doc = 'BCCM.xlsx'
        path = self.obtener_ruta_archivo(nombre_doc)
        
        if path:
            self.logica(path)
            
    def logica(self, path=None):
        if path is None:
            return
        try:
            df = pd.read_excel(path, sheet_name='Hoja2')
            df = df.replace(to_replace=';', value='-', regex=True)
            
            if (df["Tipo"] == "Resultados").any():
                df = self.cuentas_cumplen(df)
            else:
                pass
            
            df["Mes"] = self.variables.nombre_mes()
            df["Año"] = self.variables.date_movement_config_document().year
            df["Año"] = df["Año"].astype(object)
            
            
            columnas_bol=df.select_dtypes(include=bool).columns.tolist()
            df[columnas_bol] = df[columnas_bol].astype(str)
            
            df = df.drop(df.index[-2:])
            self.nombre_final = os.path.basename(path)
            self.variables.guardar_datos_dataframe(self.nombre_final, df, self.concesionario)
            
        except Exception as e:
            error_message = f"Ocurrió un error: {str(e)}\n\nDetalles: {traceback.format_exc()}"
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror("Error", error_message)
            root.quit()
            
    def cuentas_cumplen(self, df):
        if df is not None:
            codigos = pd.read_json(self.variables.bcc_codigos_vs_cuentas)
            patron = r"^\d+(-\d+){3}$"
            
            Cumplen_cuenta = [bool(re.match(patron, valor)) for valor in df["Cuenta"]]
            df.insert(1, 'Cumple_la_cuenta', Cumplen_cuenta, False)
            
            codigos['Cuenta'] = codigos['Cuenta'].astype(str)
            df = pd.merge(df, codigos[['Cuenta', 'Codigo']], on='Cuenta', how='left')
            columna_codigos = df.pop('Codigo')
            df.insert(2, 'Codigo', columna_codigos, False)
            df["Codigo"] = df["Codigo"].fillna("Sin codigo")
            
        return df

