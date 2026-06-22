# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import traceback
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios
from ...globalModulesShare.mensajes_alertas import Mensajes_Alertas

class VentasPerdidas(Variables):
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        self.df_final = pd.DataFrame()
        self.documentos_ventasperdidas_sucursal = [
            {"archivo" : "VPMATRIZ.xls", "sucursal" : "Matriz Cordoba"},
            {"archivo" : "VPTREBOL.xls", "sucursal" : "Trebol"},
            {"archivo" : "VPVERACRUZ.xls", "sucursal" : "Veracruz"},
            {"archivo" : "VPORIZABA.xls", "sucursal" : "Orizaba"},
            {"archivo" : "VPTEHUACAN.xls", "sucursal" : "Tehuacan"},
            {"archivo" : "VPVILLAHERMOSA.xls", "sucursal" : "Villahermosa"},
            {"archivo" : "VPCOATZACOALCOS.xls", "sucursal" : "Coatzacoalcos"},
            {"archivo" : "VPMERIDA.xls", "sucursal" : "Merida"},
            {"archivo" : "VPOAXACA.xls", "sucursal" : "Oaxaca"},
            {"archivo" : "VPTUXTLA1.xls", "sucursal" : "Tuxtla1"},
            {"archivo" : "VPTUXTLA2.xls", "sucursal" : "Tuxtla2"},
        ]
        
        self.ruta_ventasperdidas = None
        self.ruta_base = self.variables.ruta_Trabajos_kwe
            
    def venta_perdida_matriz(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
                    self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_trebol(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_veracruz(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_orizaba(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_tehuacan(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_villahermosa(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_coatzacoalcos(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_merida(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_oaxaca(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_tuxtla1(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()
    def venta_perdida_tuxtla2(self, nombre_archivo = None, df = None):
        if self.df_final.empty:
            self.comprobar_existencia_ventasperdidas()
        documento = nombre_archivo
        if df is None:
            self.comprobar_documento(documento = documento, df = df)
        self.guardar_todo()

    def Aceptar_callback(self):
        return

    def lecturaDocumentoVendedores(self):
        if not os.path.exists(self.variables.rutaVendedoresVentasPerdidadKWESTE):
            return False, pd.DataFrame()
        
        documento = pd.read_json(self.variables.rutaVendedoresVentasPerdidadKWESTE)
        
        if not documento.empty:
            print(documento)
            return True, documento
        else:
            return False, documento
            
    def proceso(self, nombre_documento = None, df = None):
        estadoDocumentoVendedores, documentoVendedores = self.lecturaDocumentoVendedores()
        if documentoVendedores.empty or documentoVendedores is None:
            return pd.DataFrame(), False
        
        mapeo = dict(zip(documentoVendedores["Usuario"].str.strip(), documentoVendedores["Departamento"]))
        self.nombre_doc = nombre_documento
        if df is None:
            path = os.path.join(self.variables.ruta_Trabajos_kwe, self.nombre_doc)
            df = pd.read_excel(path, sheet_name=0)
        else:
            df = df
        df = df.replace(to_replace=";", value="-", regex=True)
        df = df.drop(df.index[-1])
        df.drop(["Hora"], axis=1, inplace=True)
        for column_name in df.columns:
            if "fecha" in column_name.lower():
                df = self.variables.global_date_format_america(df, column_name)
        df["Mes"] = df["Fecha"].apply(lambda x:self.variables.nombre_mes_completo_base_columna(x))
        df["Año"] = df["Fecha"].apply(lambda x:self.variables.nombre_año_completo_base_columna(x))
        df.insert(0, "VP", 1, allow_duplicates=False)
        df["Usuario"] = df["Usuario"].str.strip()
        df["Departamento"] = df["Usuario"].map(mapeo).fillna("Sin Asignar")
        col_venta_perdida_concat = "VP-" + df["Venta Perdida"].astype(int).astype(str)
        df["Venta Perdida"] = col_venta_perdida_concat
        for column_name in df.columns:
            if "fecha" in column_name.lower():
                df = self.variables.global_date_format_dmy_mexican(df, column_name)

        columnas_bol = df.select_dtypes(include=bool).columns.tolist()
        df[columnas_bol] = df[columnas_bol].astype(str)

        return df, False

    def comprobar_documento(self, documento = None, df = None):
        ruta_completa = os.path.join(self.ruta_base, documento)
        if not os.path.exists(ruta_completa):
            print(f"El documento {documento} no existe")
            return

        df, es_fila_en_cero = self.proceso(nombre_documento = documento, df = df)

        if df is None or df.empty:
            return

        sucursal = df["Sucursal"].iloc[0]
        departamentos_validos = []

        try:
            primer_servicio = df[df["Departamento"].str.lower() == "servicio"]["Departamento"].iloc[0]
            departamentos_validos.append(primer_servicio)
        except IndexError:
            print("No se encontró 'servicio'")

        try:
            primer_refaccion = df[df["Departamento"].str.lower() == "refacciones"]["Departamento"].iloc[0]
            departamentos_validos.append(primer_refaccion)
        except IndexError:
            print("No se encontró 'refacciones'")

        if self.df_final is not None and departamentos_validos:
            self.df_final = self.df_final[~(
                (self.df_final["Sucursal"] == sucursal) & 
                (self.df_final["VP"] == 0) & 
                (self.df_final["Departamento"].isin(departamentos_validos))
            )]
            
            

        self.df_final = pd.concat([self.df_final, df], ignore_index=True)
        print(f"Documento procesado y agregado: {documento}")
        
    def comprobar_existencia_ventasperdidas(self):
        self.df_final = None
        for archivo in os.listdir(self.variables.ruta_exitosos_kwe):
            if "ventasperdidas" in archivo:
                self.ruta_ventasperdidas = os.path.join(self.variables.ruta_exitosos_kwe, archivo)

        if self.ruta_ventasperdidas and os.path.exists(self.ruta_ventasperdidas):
            self.df_final = pd.read_excel(self.ruta_ventasperdidas)
            print("Archivo encontrado y abierto")
        else:
            df_filas_cero = []
            for item in self.documentos_ventasperdidas_sucursal:
                sucursal = item["sucursal"]
                fila = self.creacion_filas_en_cero(documento_con_contenido=False, sucursal=sucursal)
                df_filas_cero.append(fila)
            self.df_final = pd.concat(df_filas_cero, ignore_index=True)
        print("Se crearon filas en cero para todas las sucursales")
            
    def creacion_filas_en_cero(self, documento_con_contenido, sucursal, refacciones = None):
        def crear_fila(departamento):
            fecha = Variables().date_movement_config_document()
            return pd.DataFrame({
                "VP": [0],
                "Venta Perdida": ["-"],
                "Id. Cliente": [0],
                "Nombre Cliente": ["-"],
                "Núm. Artículo": ["-"],
                "Artículo": ["-"],
                "Motivo": ["NO EXIST EN SUCURSAL (MOVTO)"],
                "Cantidad": [0],
                "Fecha": [fecha],
                "Hora": [fecha],
                "Comentario": ["-"],
                "Usuario": ["-"],
                "Departamento": [departamento],
                "Sucursal": [sucursal],
                "Programa": ["Ventas Perdidas"],
                "Tipo de Inventario": ["Refacciones"],
                "Precio": [0],
                "Clasificación": ["E"],
                "Desc. Clasificación": ["Sin Eventos"],
                "Costo": [0],
                "Total": [0],
                "Id. Competidor": [0],
                "Competidor": ["-"],
                "Precio Competidor": [0],
                "Moneda Competidor": ["-"]
            })

        dfs = []

        fila_refacciones = crear_fila("Refacciones")
        dfs.append(fila_refacciones)
        fila_servicio = crear_fila("Servicio")
        dfs.append(fila_servicio)
        if dfs:
            fila_dataframe = pd.concat(dfs, ignore_index=True)
            fila_dataframe["Mes"] = fila_dataframe["Fecha"].apply(lambda x:self.variables.nombre_mes_completo_base_columna(x))
            fila_dataframe["Año"] = fila_dataframe["Fecha"].apply(lambda x:self.variables.nombre_año_completo_base_columna(x))
            hora = pd.to_datetime(fila_dataframe["Hora"])
            fila_dataframe["Hora"] = hora.dt.strftime('%I:%M:%S %p').astype(str)
            for column_name in fila_dataframe.columns:
                if "fecha" in column_name.lower():
                    fila_dataframe = self.variables.global_date_format_dmy_mexican(fila_dataframe, column_name)
            return fila_dataframe

        return pd.DataFrame()
    
    def guardar_todo(self):
        if not self.df_final.empty:
            self.variables.guardar_xls("ventasperdidas", self.df_final, self.concesionario)
            print("Archivo final de ventas perdidas guardado correctamente.")
        else:
            print("No hay datos para guardar.")
