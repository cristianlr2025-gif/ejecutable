# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios
class Credito(Variables):
    def __init__(self, nombre_archivo = None, df = None):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        self.nombre_doc = nombre_archivo
        self.nombre_doc2 = "CEG.xlsx"
        if df is None:
            path =  os.path.join(self.variables.ruta_Trabajos_kwe,self.nombre_doc)
            try:
                df = pd.read_excel(path, sheet_name="Hoja2")
            except:
                df = pd.read_excel(path, sheet_name=0)
        else:
            df = df
        df2 = df[df.columns[0:52]].copy()
        df2 = df2.replace(to_replace = ";", value = "_", regex = True)
        df2.columns = df2.columns.str.replace(" ", "_")
        df2.insert(loc=2,column="Clasificacion",value="CLIENTES GENERALES", allow_duplicates = False)
        array_excepto_clientes = ["KENWORTH","PACCAR PARTS MEXICO", "PACCAR FINANCIAL MEXICO", "PACLEASE MEXICANA", "DISTRIBUIDORA MEGAMAK", "SEGUROS", "SEGURO", "GRUPO NACIONAL PROVINCIAL"]
        df2.loc[df2["Cliente"].str.contains("KENWORTH") & ~df2["Cliente"].str.contains("KENWORTH MEXICANA"), "Clasificacion"] = "CONCESIONARIOS"
        df2.loc[df2["Cliente"] == "KENWORTH MEXICANA", "Clasificacion"] = "KENMEX"
        df2.loc[df2["Cliente"] == "PACCAR PARTS MEXICO", "Clasificacion"] = "PACCAR PARTS"
        df2.loc[df2["Cliente"] == "DISTRIBUIDORA MEGAMAK", "Clasificacion"] = "MEGAMAK"
        df2.loc[(df2["Cliente"] == "PACCAR FINANCIAL MEXICO") | (df2["Cliente"] == "PACLEASE MEXICANA"), "Clasificacion"] = "PLM"
        df2.loc[(df2["Cliente"].str.contains('SEGUROS')) | (df2["Cliente"].str.contains('SEGURO')) | (df2["Cliente"] == 'GRUPO NACIONAL PROVINCIAL'), "Clasificacion" ]= "SEGUROS"
        df2.loc[~df2["Cliente"].str.contains("|".join(array_excepto_clientes)), "Clasificacion"] = "CLIENTES GENERALES"
        for column_name in df2.columns:
            if "fecha" in column_name.lower():
                df2 = self.variables.global_date_format_america(df2, column_name)
            else:
                pass

        valor_loc = 1
        for columna in df2:
            if ("fecha_vencimiento" == columna.lower()):
                df2.insert(loc=valor_loc, column="Semana", value = "S-" + (df2["Fecha_Vencimiento"].dt.isocalendar().week).map(str), allow_duplicates=False)
            valor_loc +=1

        for column_name in df2.columns:
            if "fecha" in column_name.lower():
                df2 = self.variables.global_date_format_dmy_mexican(df2, column_name)
            else:
                pass
        df2["Estado_Vencimiento"] = ""

        df2.loc[(df2["No_vencido"] != 0), "Estado_Vencimiento"] = "No Vencido"
        df2.loc[(df2["1_a_30_días"] != 0), "Estado_Vencimiento"] = "1 a 30"
        df2.loc[(df2["_31_a_60_días"] != 0), "Estado_Vencimiento"] = "31 a 60"
        df2.loc[(df2["_61_a_90_días"] != 0), "Estado_Vencimiento"] = "61 a 90"
        df2.loc[(df2["+_de_90_días"] != 0), "Estado_Vencimiento"] = "+ de 90"

        df2.columns = df2.columns.str.replace("_", " ")

        columnas_bol=df2.select_dtypes(include=bool).columns.tolist()
        df2[columnas_bol] = df2[columnas_bol].astype(str)
        if nombre_archivo is None and df is None:
            self.variables.guardar_datos_dataframe(self.nombre_doc, df2, self.concesionario)
        else:
            self.variables.guardar_datos_dataframe(nombre_archivo, df2, self.concesionario)


        
        CreditoGlobal = df2.copy()
        CreditoGlobal.drop(["Clasificacion","Semana", "Estado Vencimiento"], axis=1, inplace=True)
        CreditoGlobal["Mes"] = self.variables.nombre_mes_actual_abreviado()
        self.variables.guardar_datos_dataframe(self.nombre_doc2, CreditoGlobal, self.concesionario)