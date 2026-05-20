# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
import numpy as np
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class SaldosBalanzaCarteraController:
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        self.balanza_ = None
        self.cartera_ = None
        self.saldos_dict = None
        self.saldos_dic_2003 = None
        self.nombre_final = None
        self.cuenta1004 = None
        self.cuenta2003 = None
        
    def obtener_ruta_archivo(self, nombre_doc):
        ruta_documento = os.path.join(self.variables.ruta_Trabajos_kwe, nombre_doc)
        
        if os.path.exists(ruta_documento):
            return ruta_documento
        else:
            return None
    
    def comprobar_saldos2001(self, nombre_doc):
        if self.saldos_dict is None or self.balanza_ is None:
            return
        self.mezclar_datos2001(nombre_doc)
        
    def balanza(self, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            nombre_doc = 'BES.xlsx'
            ruta = self.obtener_ruta_archivo(nombre_doc)
            if ruta:
                self.proceso_balanza(ruta_documento=ruta)
        else:
            self.proceso_balanza(nombre_archivo=nombre_archivo, df=df)
    
    def balanza_mes(self, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            nombre_doc = 'BESM.xlsx'
            ruta = self.obtener_ruta_archivo(nombre_doc)
            if ruta:
                self.proceso_balanza(ruta_documento=ruta)
        else:
            self.proceso_balanza(nombre_archivo=nombre_archivo, df=df)
    
    def cartera(self, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            nombre_doc = 'CES.xlsx'
            ruta = self.obtener_ruta_archivo(nombre_doc)
            if ruta:
                self.proceso_cartera(ruta_documento=ruta)
        else:
            self.proceso_cartera(nombre_archivo=nombre_archivo, df=df)
            
    def cartera_mes(self, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            nombre_doc = 'CESM.xlsx'
            ruta = self.obtener_ruta_archivo(nombre_doc)
            if ruta:
                self.proceso_cartera(ruta_documento=ruta)
        else:
            self.proceso_cartera(nombre_archivo=nombre_archivo, df=df)
    
    def proceso_balanza(self, ruta_documento = None, nombre_archivo = None, df = None):
        if ruta_documento is None and nombre_archivo is None and df is None:
            return
        elif nombre_archivo is None and df is None:
            doc = pd.read_excel(ruta_documento, sheet_name='Hoja2')
        else:
            doc = df
        
        doc = doc.replace(to_replace = ";", value = "_", regex = True)
        cuenta1004_2003 = doc[doc["Cuenta"].astype(str).str.contains("1004|2003", na=False)]
        cuenta1004_2003["num_depa"] = cuenta1004_2003["Cuenta"].str.split("-").str[1]
        cuenta1004_2003["clienteid"] = cuenta1004_2003["Cuenta"].str.split("-").str[2]
        cuenta1004_2003["Mes"] = self.variables.nombre_mes()
        cuenta1004_2003["Año"] = self.variables.date_movement_config_document().year
        cuenta1004_2003["Año"] = cuenta1004_2003["Año"].astype(object)
        cuenta1004_2003["departamento_"] = np.where(
            cuenta1004_2003["num_depa"].isin(["3", "9"]),
            "PosVenta",
            np.where(
                cuenta1004_2003["num_depa"].isin(["1", "2", "7", "8"]),
                "Comercial",
                ""
            )
        )
        cuenta1004_2003["clienteid"] = cuenta1004_2003["clienteid"].fillna("")
        cuenta1004_2003["idCliente"] = cuenta1004_2003["clienteid"].astype(str) + cuenta1004_2003["Mes"] + cuenta1004_2003["departamento_"].astype(str)
        cuenta1004_2003.columns = cuenta1004_2003.columns.str.strip()
        columnas_bol=cuenta1004_2003.select_dtypes(include=bool).columns.tolist()
        cuenta1004_2003[columnas_bol] = cuenta1004_2003[columnas_bol].astype(str)
        self.balanza_ = cuenta1004_2003.copy()
        if nombre_archivo is None and df is None:
            self.nombre_final = os.path.basename(ruta_documento)
        else:
            self.nombre_final = nombre_archivo
        self.comprobar_saldos1004(self.nombre_final)
        
    def proceso_cartera(self, ruta_documento = None, nombre_archivo = None, df = None):
        if ruta_documento is None and nombre_archivo is None and df is None:
            return
        elif nombre_archivo is None and df is None:
            doc = pd.read_excel(ruta_documento, sheet_name='Hoja2')
        else:
            doc = df
        doc = doc.replace(to_replace = ";", value = "_", regex = True)
        doc_fact_nota = doc[doc["Tipo"].isin(["Nota de cargo", "Factura", 'Anticipo'])]
        doc_fact_nota["Mes"] = self.variables.nombre_mes()
        doc_fact_nota["Año"] = self.variables.date_movement_config_document().year
        doc_fact_nota["Año"] = doc_fact_nota["Año"].astype(object)
        doc_fact_nota["Departamento_"] = np.where(
            doc_fact_nota["Departamento"].isin(["EQUIPO ALIADO", "VENTA DE UNIDADES NUEVAS", "VENTA DE UNIDADES USADAS"]),
            "Comercial",
            "PosVenta"
        )
        doc_fact_nota["Id. Cliente"] = doc_fact_nota["Id. Cliente"].fillna("")
        doc_fact_nota["idCliente"] = doc_fact_nota["Id. Cliente"].astype(str) + doc_fact_nota["Mes"] + doc_fact_nota["Departamento_"]
        pasivos = doc_fact_nota.query("`Tipo` == ['Factura', 'Nota de cargo']").copy()
        saldos_sumados_1004 = pasivos.groupby("idCliente", as_index=False).agg({
            "Departamento_": "first",
            "Saldo": "sum"
        })
        self.saldos_dict = saldos_sumados_1004.set_index("idCliente")["Saldo"].to_dict()
        activos = doc_fact_nota.query("`Tipo` == 'Anticipo'").copy()
        saldos_sumados_2003 = activos.groupby("Id. Cliente", as_index=False).agg({
            "Saldo": "sum"
        })
        self.saldos_dic_2003 = saldos_sumados_2003.set_index('Id. Cliente')['Saldo'].to_dict()
        doc_fact_nota= self.clasificacion_concepto_cartera(doc_fact_nota)
        doc_fact_nota.drop(["idCliente", "Órdenes Servicio"], axis=1, inplace=True)
        columnas_bol=doc_fact_nota.select_dtypes(include=bool).columns.tolist()
        doc_fact_nota[columnas_bol] = doc_fact_nota[columnas_bol].astype(str)
        for column_name in doc_fact_nota.columns:
            if "fecha" in column_name.lower():
                doc_fact_nota = self.variables.global_date_format_dmy_mexican(doc_fact_nota, column_name)
                
        if nombre_archivo is None and df is None:
            self.nombre_final = os.path.basename(ruta_documento)
        else:
            self.nombre_final = nombre_archivo
        self.variables.guardar_datos_dataframe(self.nombre_final, doc_fact_nota, self.concesionario)
        self.comprobar_saldos1004(self.nombre_final)
        
    def comprobar_saldos1004(self, nombre_doc):
        if self.saldos_dict is None or self.balanza_ is None:
            return
        self.mezclar_datos1004(nombre_doc)
        
    def mezclar_datos1004(self, nombre_documento):
        nombre = nombre_documento.split(".")[0]
        nombre_documento_completo = f"{nombre}.xlsx"
        documento_balanza = self.balanza_
        documento_saldos = self.saldos_dict
        documento_saldos_2003 = self.saldos_dic_2003
        print(documento_saldos_2003)
        
        documento_balanza["Saldo_En_Cartera"] = 0.0

        df_filtrado_1004 = documento_balanza[
            (documento_balanza["Cuenta"].astype(str).str.contains("1004", na=False)) & 
            (documento_balanza["SaldoFinalDeudor"] != 0)
        ]
        idx_max_1004 = df_filtrado_1004.groupby("idCliente")["SaldoFinalDeudor"].idxmax()
        mask_1004 = documento_balanza.index.isin(idx_max_1004) & (documento_balanza["SaldoFinalDeudor"] != 0)
        documento_balanza.loc[mask_1004, "Saldo_En_Cartera"] = documento_balanza.loc[mask_1004, "idCliente"].map(documento_saldos)

        df_filtrado_2003 = documento_balanza[
            (documento_balanza["Cuenta"].astype(str).str.contains("2003", na=False)) & 
            (documento_balanza["SaldoFinalAcreedor"] != 0)
        ]
        
        df_filtrado_2003["clienteid"] = pd.to_numeric(df_filtrado_2003["clienteid"], errors='coerce')
        df_filtrado_2003 = df_filtrado_2003.dropna(subset=["clienteid"])
        
        idx_max_2003 = df_filtrado_2003.groupby("clienteid")["SaldoFinalAcreedor"].idxmax()
        
        documento_balanza["clienteid"] = pd.to_numeric(documento_balanza["clienteid"], errors='coerce')
        
        mask_2003 = documento_balanza.index.isin(idx_max_2003) & (documento_balanza["SaldoFinalAcreedor"] != 0) & (documento_balanza["Saldo_En_Cartera"] == 0)
        
        documento_balanza.loc[mask_2003, "Saldo_En_Cartera"] = documento_balanza.loc[mask_2003, "clienteid"].map(documento_saldos_2003)
        documento_balanza.loc[documento_balanza["Cuenta"].astype(str).str.contains("2003", na=False), ["num_depa", "departamento_"]] = ""
        documento_balanza["Saldo_En_Cartera"] = documento_balanza["Saldo_En_Cartera"].fillna(0)
        documento_balanza.drop(["idCliente"], axis=1, inplace=True)
        columnas_bol=documento_balanza.select_dtypes(include=bool).columns.tolist()
        documento_balanza[columnas_bol] = documento_balanza[columnas_bol].astype(str)
        for column_name in documento_balanza.columns:
            if "fecha" in column_name.lower():
                documento_balanza = self.variables.global_date_format_dmy_mexican(documento_balanza, column_name)
        self.variables.guardar_datos_dataframe(nombre_documento_completo, documento_balanza, self.concesionario)
    
    def balanza2001(self, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            nombre_doc = 'BVSCP.xlsx'
            ruta = self.obtener_ruta_archivo(nombre_doc)
            if ruta:
                self.proceso_balanza2001(ruta_documento=ruta)
        else:
            self.proceso_balanza2001(nombre_archivo=nombre_archivo, df=df)
    
    def balanza_mes2001(self, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            nombre_doc = 'BVSCPM.xlsx'
            ruta = self.obtener_ruta_archivo(nombre_doc)
            if ruta:
                self.proceso_balanza2001(ruta_documento=ruta)
        else:
            self.proceso_balanza2001(nombre_archivo=nombre_archivo, df=df)
    
    def cartera2001(self, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            nombre_doc = 'CVSBP.xlsx'
            ruta = self.obtener_ruta_archivo(nombre_doc)
            if ruta:
                self.proceso_cartera2001(ruta_documento=ruta)
        else:
            self.proceso_cartera2001(nombre_archivo=nombre_archivo, df=df)
            
    def cartera_mes2001(self, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            nombre_doc = 'CVSBPM.xlsx'
            ruta = self.obtener_ruta_archivo(nombre_doc)
            if ruta:
                self.proceso_cartera2001(ruta_documento=ruta)
        else:
            self.proceso_cartera2001(nombre_archivo=nombre_archivo, df=df)
    
    def proceso_cartera2001(self, ruta_documento, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            doc = pd.read_excel(ruta_documento, sheet_name='Hoja2')
        else:
            doc = df
        doc = doc.replace(to_replace = ";", value = "_", regex = True)
        doc_fact_nota = doc[doc["Tipo"].isin(["Nota de Cargo", "Factura", "Provisión de Compra"])]
        doc_fact_nota["Mes"] = self.variables.nombre_mes()
        doc_fact_nota["Año"] = self.variables.date_movement_config_document().year
        doc_fact_nota["Año"] = doc_fact_nota["Año"].astype(object)
        
        doc_fact_nota["idCliente"] = doc_fact_nota["Id. Proveedor"].astype(str)
        saldos_sumados = doc_fact_nota.groupby("idCliente", as_index=False).agg({
            "Saldo": "sum"
        })
        self.saldos_dict = saldos_sumados.set_index("idCliente")["Saldo"].to_dict()
        doc_fact_nota.drop(["idCliente"], axis=1, inplace=True)
        columnas_bol=doc_fact_nota.select_dtypes(include=bool).columns.tolist()
        doc_fact_nota[columnas_bol] = doc_fact_nota[columnas_bol].astype(str)
        for column_name in doc_fact_nota.columns:
            if "fecha" in column_name.lower():
                doc_fact_nota = self.variables.global_date_format_dmy_mexican(doc_fact_nota, column_name)
                
        if nombre_archivo is None and df is None:
            self.nombre_final = os.path.basename(ruta_documento)
        else:
            self.nombre_final = nombre_archivo
        self.variables.guardar_datos_dataframe(self.nombre_final, doc_fact_nota, self.concesionario)
        self.comprobar_saldos2001(self.nombre_final)
    
    def proceso_balanza2001(self, ruta_documento, nombre_archivo = None, df = None):
        if nombre_archivo is None and df is None:
            doc = pd.read_excel(ruta_documento, sheet_name='Hoja2')
        else:
            doc = df
        doc = doc.replace(to_replace = ";", value = "_", regex = True)
        cuenta = doc[doc["Cuenta"].astype(str).str.contains("2001", na=False)]
        cuenta["num_depa"] = cuenta["Cuenta"].str.split("-").str[1]
        cuenta["clienteid"] = cuenta["Cuenta"].str.split("-").str[2]
        cuenta["Mes"] = self.variables.nombre_mes()
        cuenta["Año"] = self.variables.date_movement_config_document().year
        cuenta["Año"] = cuenta["Año"].astype(object)
        cuenta["idCliente"] = cuenta["clienteid"].astype(str)
        cuenta["idCliente"] = cuenta["idCliente"].fillna("")
        cuenta.columns = cuenta.columns.str.strip()
        columnas_bol=cuenta.select_dtypes(include=bool).columns.tolist()
        cuenta[columnas_bol] = cuenta[columnas_bol].astype(str)
        self.balanza_ = cuenta.copy()
        if nombre_archivo is None and df is None:
            self.nombre_final = os.path.basename(ruta_documento)
        else:
            self.nombre_final = nombre_archivo
        self.comprobar_saldos2001(self.nombre_final)    
    
    def mezclar_datos2001(self, nombre_documento):
        nombre = nombre_documento.split(".")[0]
        nombre_documento_completo = f"{nombre}.xlsx"
        documento_balanza = self.balanza_
        documento_saldos = self.saldos_dict
        df_filtrado = documento_balanza[documento_balanza["SaldoFinalAcreedor"] != 0]
        idx_max = df_filtrado.groupby("idCliente")["SaldoFinalAcreedor"].idxmax()

        documento_balanza["Saldo_En_Cartera"] = 0.0

        mask = documento_balanza.index.isin(idx_max)

        documento_balanza.loc[mask, "Saldo_En_Cartera"] = documento_balanza.loc[mask, "idCliente"].map(documento_saldos)

        documento_balanza["Saldo_En_Cartera"] = documento_balanza["Saldo_En_Cartera"].fillna(0)

        documento_balanza.drop(["idCliente"], axis=1, inplace=True)
        columnas_bol = documento_balanza.select_dtypes(include=bool).columns.tolist()
        documento_balanza[columnas_bol] = documento_balanza[columnas_bol].astype(str)
        for column_name in documento_balanza.columns:
            if "fecha" in column_name.lower():
                documento_balanza = self.variables.global_date_format_dmy_mexican(documento_balanza, column_name)

        self.variables.guardar_datos_dataframe(nombre_documento_completo, documento_balanza, self.concesionario)
    
    def clasificacion_concepto_cartera(self, dataframe = None):
        filtro_documentos_por_cobrar = ["EQUIPO ALIADO", "VENTA DE UNIDADES NUEVAS", "VENTA DE UNIDADES USADAS"]
        filtro_cuentas_por_cobrar = ["ADMINISTRACION", "FINANCIAMIENTO Y SEGUROS", "REFACCIONES", "TALLER DE SERVICIO", "Tráfico y Logística"]
        filtro_cuentas_por_cobrar_excluye_cliente = ["KENWORTH MEXICANA", "DISTRIBUIDORA MEGAMAK"]
        filtro_garantias_por_cobrar_cliente_kenworth = ["KENWORTH MEXICANA"]
        filtro_garantias_por_cobrar_cliente_diversas = ["DISTRIBUIDORA MEGAMAK"]
        
        if dataframe is None or dataframe.empty:
            return dataframe
        dataframe["Cliente"].fillna("", inplace=True)
        dataframe["Departamento"].fillna("", inplace=True)
        
        dataframe.loc[dataframe["Departamento"].str.contains("|".join(filtro_documentos_por_cobrar)), "Concepto"] = "Documentos Por Cobrar - Tractocamiones"
        dataframe.loc[dataframe["Departamento"].str.contains("|".join(filtro_cuentas_por_cobrar)) & (~dataframe["Cliente"].str.contains("|".join(filtro_cuentas_por_cobrar_excluye_cliente))), "Concepto"] = "Cuentas Por Cobrar - Partes, Servicio, Carrocería"
        dataframe.loc[dataframe["Cliente"].str.contains("|".join(filtro_garantias_por_cobrar_cliente_kenworth)), "Concepto"] = "Garantías Por Cobrar - KENWORTH"
        dataframe.loc[dataframe["Cliente"].str.contains("|".join(filtro_garantias_por_cobrar_cliente_diversas)), "Concepto"] = "Garantías Por Cobrar - Diversas"

        return dataframe
        
        
        