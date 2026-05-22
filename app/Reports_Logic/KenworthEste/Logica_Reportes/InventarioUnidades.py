# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios
class InventarioUnidades():
    def __init__(self):
        super().__init__()
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        
    def inventarioKWESTE(self, nombre_archivo = None, df = None):
        nombre_doc = nombre_archivo
        if df is None:
            self.logica(nombre_archivo=nombre_doc, df = None)
        else:
            self.logica(nombre_archivo = nombre_doc, df = df)
        
    def inventarioContabilidadMensual(self, nombre_archivo = None, df = None):
        nombre_doc = nombre_archivo
        if df is None:
            self.logica(nombre_archivo=nombre_doc, df = None)
        else:
            self.logica(nombre_archivo = nombre_doc, df = df)
    
    def inventarioContabilidadCierre(self, nombre_archivo = None, df = None):
        nombre_doc = nombre_archivo
        if df is None:
            self.logica(nombre_archivo=nombre_doc, df = None)
        else:
            self.logica(nombre_archivo = nombre_doc, df = df)
        
    def logica(self, nombre_archivo = None, df = None):
        if df is None:
            path = os.path.join(self.variables.ruta_Trabajos_kwe, nombre_archivo)
            try:
                df = pd.read_excel(path, sheet_name="Hoja2", dtype={
                "Semana Fab.":float,
                "Dias Inv.": float,
                "Precio Lista": float,
                "CTB": float,
                "Kilometraje": float,
                "Fact. Compra TipoCambio": float
            })
            except:
                df = pd.read_excel(path, sheet_name=0 , dtype={
                "Semana Fab.":float,
                "Dias Inv.": float,
                "Precio Lista": float,
                "CTB": float,
                "Kilometraje": float,
                "Fact. Compra TipoCambio": float
            })
        else:
            df = df
        
        df1 = df.copy()
        df1.columns = df1.columns.str.replace(" ", "_")
        df1.insert(
            loc = 5,
            column = "Año Modelo",
            value = "AM"+df1["Año_Modelo"].map(str),
            allow_duplicates = True
        )
        col_serie = "S-" + df1["Serie"].map(str)
        df1["Serie"] = col_serie
        
        df1["TipoInv"] = df1["Tipo_Docto."].apply(lambda x:self.ClasificacionTipoInv(x))
        for column_name in df1.columns:
                if "f." in column_name.lower() or "fecha" in column_name.lower():
                    df1 = self.variables.global_date_format_america(df1, column_name)
                    df1 = self.variables.global_date_format_dmy_mexican(df1, column_name)
                else:
                    pass

        df1.drop(["Año_Modelo"], axis=1, inplace=True)
        df1["Mes"] = self.variables.nombre_mes()
        df1["Año"] = self.variables.date_movement_config_document().year
        columnas_bol=df1.select_dtypes(include=bool).columns.tolist()
        df1[columnas_bol] = df1[columnas_bol].astype(str)
        df1.columns = df1.columns.str.replace("_", " ")
        if nombre_archivo == "IUC.xlsx":
            df1["Año"] = "A" + df1["Año"].map(str)
            df1["Año Fab"] = "A" + df1["Año Fab"].fillna(0).astype(int).astype(str)
            columnas_float=df1.select_dtypes(include=float).columns.tolist()
            df1[columnas_float] = df1[columnas_float].fillna(0).apply(lambda col: col.map(lambda x: f"{x:.2f}"))
        
        self.variables.guardar_datos_dataframe(nombre_archivo, df1, self.concesionario)
    
    def ClasificacionTipoInv(self, valor):
            if (valor == "Factura"):
                return "Propia"
            else:
                return "Consigna"
    
    