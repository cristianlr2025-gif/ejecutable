# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios
class Inventario(Variables):
    def __init__(self, nombre_archivo = None, df = None):
        self.variables = Variables()
        self.concesionario = Concesionarios().concesionarioEste
        self.m = self.variables.marcas_refacciones_fun()

        self.nombre_doc = nombre_archivo
        self.nombre_doc2 = 'ICDE.xlsx'
        if df is None:
            path = os.path.join(self.variables.ruta_Trabajos_kwe,self.nombre_doc)
            try:
                df = pd.read_excel(path, sheet_name="Hoja2")
            except:
                df = pd.read_excel(path, sheet_name=0)
        else:
            df = df
        df = df.replace(to_replace=";", value="-", regex=True)
        df2 = df[df.columns[0:36]].copy()
# Invetario Costeado        
        df2.insert(loc=27,column="Fecha_Hoy",value=self.variables.date_movement_config_document(), allow_duplicates=False)
        for column_name in df2.columns:
            if "fecha" in column_name.lower():
                df2 = self.variables.global_date_format_america(df2, column_name)
            else:
                pass
        Antiguedad = (df2["Fecha_Hoy"] - df2["Fecha Entrada"]).apply(lambda x : x.days)

        df2.insert(loc=28,column="Antigüedad",value=Antiguedad,allow_duplicates=False)
        df2 = df2.sort_values(by=["Antigüedad"],ascending=True)
        df2["ClasDias"] = ""
        for index, valor in df2["Antigüedad"].items():
            if (valor < 0):
                try:
                    df2.loc[index,"Antigüedad"] = 0
                except:
                    pass
            else:
                pass
        
        df2["ClasDias"] = df2["Antigüedad"].apply(lambda x:self.ClasDias(x))
        df2.drop(["Fecha_Hoy"], axis=1, inplace=True)
        df_inventarioCosteado = df2.copy()
# Inventario por dia
        df_inventarioCosteadoxDia = df2.copy()
        df_inventarioCosteadoxDia.drop(['ClasDias'], axis=1, inplace=True)
        df_inventarioCosteadoxDia["Fecha_Dias"] = self.variables.date_movement_config_document()
        df_inventarioCosteadoxDia["ClasSF"] = ""
        df_inventarioCosteadoxDia["ClasSF"] = df_inventarioCosteadoxDia.apply(lambda fila:self.ClasSF_TipoDocumento(fila["TipoDocumento"], fila["ClasSF"]),axis=1)
        df_inventarioCosteadoxDia["ClasSF"] = df_inventarioCosteadoxDia.apply(lambda fila:self.ClasSF_Almacen(fila["Almacén"],fila["TipoDocumento"], fila["ClasSF"]),axis=1)
        df_inventarioCosteadoxDia["Marca"] = df_inventarioCosteadoxDia.apply(
            lambda fila: pd.Series(
                self.marca_inventario(
                    fila["Núm Artículo"], fila["Número Categoría"], fila["Categoría"]
                )
            ),
            axis=1,
        )
        df_inventarioCosteadoxDia["Mes"] = self.variables.nombre_mes_actual_abreviado()
        df_inventarioCosteadoxDia["ClassAlmacen"] = "Inventario"
        df_inventarioCosteadoxDia.insert(12, "ClassAlmacen", df_inventarioCosteadoxDia.pop("ClassAlmacen"))
        df_inventarioCosteadoxDia.loc[df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("infan"), "ClassAlmacen"] = "Inventario de Seguridad"
        df_inventarioCosteadoxDia.loc[df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("mx"), "ClassAlmacen"] = "Inventario de Seguridad"
        df_inventarioCosteadoxDia.loc[df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("kw45"), "ClassAlmacen"] = "Inventario de Seguridad"
        df_inventarioCosteadoxDia.loc[df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("t380"), "ClassAlmacen"] = "Inventario de Seguridad"
        df_inventarioCosteadoxDia.loc[df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("t680"), "ClassAlmacen"] = "Inventario de Seguridad"
        df_inventarioCosteadoxDia.loc[df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("daf"), "ClassAlmacen"] = "Inventario de Seguridad"
        df_inventarioCosteadoxDia.loc[df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("servicio express"), "ClassAlmacen"] = "Inventario de Seguridad"
        df_inventarioCosteadoxDia.loc[df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("ultrashift"), "ClassAlmacen"] = "Inventario de Seguridad"
        df_inventarioCosteadoxDia.loc[(df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("rescates")) | 
                                     (df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("rescate")), "ClassAlmacen"] = "Inventario de Seguridad"
        df_inventarioCosteadoxDia.loc[(df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("con ")) | 
                                     ( df_inventarioCosteadoxDia["Almacén"].str.lower().str.contains("consig")), "ClassAlmacen"] = "Consigna"
        columnas_bol=df_inventarioCosteadoxDia.select_dtypes(include=bool).columns.tolist()
        df_inventarioCosteadoxDia[columnas_bol] = df_inventarioCosteadoxDia[columnas_bol].astype(str)
        columnas_bol=df_inventarioCosteado.select_dtypes(include=bool).columns.tolist()
        df_inventarioCosteado[columnas_bol] = df_inventarioCosteado[columnas_bol].astype(str)

        for column_name in df_inventarioCosteado.columns:
            if "fecha entrada" in column_name.lower():
                df_inventarioCosteado = self.variables.global_date_format_mdy_america(df_inventarioCosteado, column_name)
            elif "fecha" in column_name.lower():
                df_inventarioCosteado = self.variables.global_date_format_dmy_mexican(df_inventarioCosteado, column_name)
        
        for column_name in df_inventarioCosteadoxDia.columns:
            if "fecha" in column_name.lower() and column_name != "Fecha_Dias":
                df_inventarioCosteadoxDia = self.variables.global_date_format_dmy_mexican(df_inventarioCosteadoxDia, column_name)
            elif column_name.lower() == 'fecha_dias':
                df_inventarioCosteadoxDia = self.variables.global_date_format_mdy_america(df_inventarioCosteadoxDia, column_name)

        self.variables.guardar_datos_dataframe(self.nombre_doc, df_inventarioCosteado, self.concesionario)
        
        self.variables.guardar_datos_dataframe(self.nombre_doc2, df_inventarioCosteadoxDia, self.concesionario)

    def ClasDias(self, valor):
        if (valor >= 0 and valor <= 90):
            return "1 a 90"
        elif (valor >= 91 and valor <= 180):
            return "91 a 180"
        elif (valor >= 181 and valor <= 270):
            return "181 a 270"
        elif (valor >= 271 and valor <= 360):
            return "271 a 360"
        elif (valor >= 361):
            return "Mas de 360"
        else:
            pass

    def ClasSF_TipoDocumento(self, valor_TipoDocumento,valor_almacen):
        if (valor_TipoDocumento.lower() == "inventario"):
            return "Almacen"
        elif (valor_TipoDocumento.lower() == "requisiciones"):
            return "Requisiciones"
        elif (valor_TipoDocumento.lower() == "salidas en vale"):
            return "Salidas en Vale"
        elif ((valor_TipoDocumento.lower() == "traspaso de entrada") | (valor_TipoDocumento.lower() == "traspaso de salida")):
            return "Traspaso"
        elif (valor_TipoDocumento.lower() == "venta"):
            return "Venta"
        else:
            return valor_almacen
    
    def ClasSF_Almacen(self, valor_almacen,tipo_documento, valor_clasSF):
        if (("consig" in valor_almacen.lower() or "con " in valor_almacen.lower()) and "inventario" in tipo_documento.lower()):
            return "Consignas"
        elif ("rescates" in valor_almacen.lower() or "rescate" in valor_almacen.lower() and "inventario" in tipo_documento.lower()):
            return "Rescates"
        elif ("infant" in valor_almacen.lower() or "infantCare" in valor_almacen.lower() and "inventario" in tipo_documento.lower()):
            return "InfantCare"
        elif ("mx" in valor_almacen.lower() and "inventario" in tipo_documento.lower()):
            return "Motor MX"
        elif ("servicio express" in valor_almacen.lower() and "inventario" in tipo_documento.lower()):
            return "Servicio Express"
        elif ("ultrashift" in valor_almacen.lower() and "inventario" in tipo_documento.lower()):
            return "Ultrashift"
        else:
            return valor_clasSF

    def marca_inventario(self, numero_articulo, numero_categoria, categoria):
        for i, valor in self.m.iterrows():
            valor_articulo = valor["Número Artículo"]
            valor_num_categoria = valor["Número Categoría"]
            valor_categoria = valor["Ctegoria"]
            valor_marca = valor["Marca"]
            if (
                (str(numero_articulo) == str(valor_articulo))
                and (str(numero_categoria) == str(valor_num_categoria))
                and (str(categoria) == str(valor_categoria))
            ):
                return valor_marca
        return "SM"
    
class InventarioContabilidad:
    def __init__(self):
        self.variables = Variables()
        self.concesionario = Concesionarios().concesionarioEste
    def obtenerRutaDocumento(self, nombreDocumento = None):
        if nombreDocumento == None:
            return
        rutaDocumento = os.path.join(self.variables.ruta_Trabajos_kwe,nombreDocumento)
        return rutaDocumento
    def nomenclaturaInventarioCierre(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        if df is None:
            rutaDocumentoObtenida = self.obtenerRutaDocumento(nombreDocumento=nombre)
            if rutaDocumentoObtenida:
                self.logica(rutaObtenida=rutaDocumentoObtenida, nombre_archivo = nombre, df = None)
        else:
            self.logica(rutaObtenida=None, nombre_archivo = nombre, df = df)
                
    def nomenclaturaInventarioMes(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        if df is None:
            rutaDocumentoObtenida = self.obtenerRutaDocumento(nombreDocumento=nombre)
            if rutaDocumentoObtenida:
                self.logica(rutaObtenida=rutaDocumentoObtenida, nombre_archivo = nombre, df = None)
        else:
            self.logica(rutaObtenida=None, nombre_archivo = nombre, df = df)
            
    def logica(self, rutaObtenida, nombre_archivo = None, df = None):
        nombreDocuento = nombre_archivo
        if df is None:
            try:
                documento = pd.read_excel(rutaObtenida, sheet_name='Hoja2')
            except:
                documento = pd.read_excel(rutaObtenida, sheet_name=0)
        else:
            documento = df
            
        documento = documento.replace(to_replace=";", value="-", regex=True)
        documento = documento[documento.columns[0:36]].copy()
        documento["Fecha Hoy"] = self.variables.date_movement_config_document()
        for column_name in documento.columns:
            if "fecha entrada" in column_name.lower():
                documento = self.variables.global_date_format_mdy_america(documento, column_name)
            elif "fecha" in column_name.lower():
                documento = self.variables.global_date_format_dmy_mexican(documento, column_name)
        documento["Mes"] = self.variables.nombre_mes()
        documento["Año"] = self.variables.date_movement_config_document().year
        columnas_bol=documento.select_dtypes(include=bool).columns.tolist()
        documento[columnas_bol] = documento[columnas_bol].astype(str)
        if nombreDocuento == "ICC.xlsx":
            columnas_float=documento.select_dtypes(include=float).columns.tolist()
            documento[columnas_float] = documento[columnas_float].fillna(0)
            
        self.variables.guardar_datos_dataframe(nombreDocuento, documento, self.concesionario)