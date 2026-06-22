# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class ServicioDetallado(Variables):
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        self.clientes_plm = ["PACCAR FINANCIAL MEXICO", "PACLEASE MEXICANA"]
        self.clientes_garantia = ["KENWORTH MEXICANA", "PACCAR PARTS MEXICO", "DISTRIBUIDORA MEGAMAK"]
        self.columnas_after_cliente = ['ObjRefacc','ObjUBTRef','ObjMO', 'ObjUTBMO', 'Clasificacion Cliente']

        self.json_vendedores = self.variables.vendedores_y_depas_este_servicio()
        
    def obtenerDocumentoServicioDetallado(self, nombre_archivo = None, df = None):
        nombreDocumento =nombre_archivo
        documento = None
        if df is None:
            rutaDocumento = self.variables.obtenerRutaDocumento(
                rutaBase=self.variables.ruta_Trabajos_kwe,
                nombreDocumento=nombreDocumento
                )
            if os.path.exists(rutaDocumento):
                documento = self.logicaDesarrollo(rutaDocumento=rutaDocumento, nombreDocumento=nombreDocumento, df=None)
        elif df is not None:
            documento = self.logicaDesarrollo(rutaDocumento=None, nombreDocumento=nombreDocumento, df=df)
            
        self.variables.guardar_datos_dataframe(nombre_documento=nombreDocumento, dataframe=documento, concesionario=self.concesionario)
    
    def obtenerDocumentoServicioDetalladoTrabajosTecnicos(self, nombre_archivo = None, df = None):
        nombreDocumento = nombre_archivo
        if df is None:
            rutaDocumento = self.variables.obtenerRutaDocumento(
                rutaBase=self.variables.ruta_Trabajos_kwe,
                nombreDocumento=nombreDocumento
                )
            if os.path.exists(rutaDocumento):
                documento = self.logicaDesarrollo(rutaDocumento = rutaDocumento, nombreDocumento = nombreDocumento, df = None)
                return documento
        else:
            documento = self.logicaDesarrollo(rutaDocumento = None, nombreDocumento = nombreDocumento, df = df)
            return documento
    
    def logicaDesarrollo(self, rutaDocumento = None, nombreDocumento = None, df = None):
        if df is None:
            d = pd.read_excel(rutaDocumento, sheet_name='Hoja2')
        else:
            d = df
        d = d.fillna("")

        x = 3
        for i in self.columnas_after_cliente:
            if (x <= 6):
                d.insert(loc= x,column= i,value= 0, allow_duplicates=False)
            else:
                d.insert(loc= x,column= i,value= "CLIENTES GENERALES", allow_duplicates=False)
            x = x + 1

        d["Cliente"].fillna("", inplace=True)

        d.loc[d["Cliente"].str.contains("KENWORTH"), "Clasificacion Cliente"] = "CONCESIONARIOS"
        d.loc[(d["Cliente"] == "KENWORTH DEL ESTE") | (d["Cliente"] == ""), "Clasificacion Cliente"] = "CI"
        d.loc[d["Cliente"].str.contains("|".join(self.clientes_garantia)), "Clasificacion Cliente"] = "GARANTIA"
        d.loc[d["Cliente"].str.contains("|".join(self.clientes_plm)), "Clasificacion Cliente"] = "PLM"
        d.loc[(d["Cliente"].str.contains("SEGUROS")) | (d["Cliente"].str.contains("SEGURO")) | (d["Cliente"] == "GRUPO NACIONAL PROVINCIAL"), "Clasificacion Cliente"] = "SEGUROS"

        d.loc[d["Descripción"] == "Descuento TPK", "Subtotal"] = 0
        d.loc[d["Descripción"] == "Descuento TPK", "Margen"] = 0

        d["Unidad"].fillna("", inplace=True)
        d["Unidad"] = d.apply(lambda fila:self.unidad(fila["Unidad"]),axis=1)

        numero_orden = 'OS' + d["Número Orden"].astype(str).str.split(".").str[0].replace("nan","").fillna("")
        d["Número Orden"] = numero_orden

        d["Vendedor"] = d["Vendedor"].replace("VENDEDOR CI MATRIZ", "GERARDO MENESES N")

        d[['Depa Venta', 'Depa']] = d.apply(
            lambda fila: pd.Series(self.clasificacion_departamentos(fila["Sucursal"])), axis=1
        )
        d["Vendedor"] = d["Vendedor"].replace("ERICK G TRUJILLO M", "ERICK G TRUJILLO M SC")
        d['Centro de Costos'].fillna('', inplace=True)

        consulta_carroceria_veracruz = (d["Sucursal"] == 'Veracruz') & (d["Centro de Costos"].str.contains("BS"))
        consulta_carroceria_Matriz = (d["Sucursal"] == 'Matriz Cordoba') & (d["Centro de Costos"].str.contains("BS"))
        consulta_carroceria_Villahermosa = (d["Sucursal"] == 'Villahermosa') & (d["Centro de Costos"].str.contains("BS"))
        consulta_sureste = (d["Centro de Costos"].str.contains("SURESTE"))
        d.loc[consulta_carroceria_veracruz, ["Depa Venta", "Depa"]] = ["Carroceria", "Carroceria Veracruz"]
        d.loc[consulta_carroceria_Matriz, ["Depa Venta", "Depa"]] = ["Carroceria", "Carroceria Matriz"]
        d.loc[consulta_carroceria_Villahermosa, ["Depa Venta", "Depa"]] = ["Carroceria", "Carroceria Villahermosa"]
        d.loc[consulta_sureste, ["Depa Venta", "Depa"]] = ["SURESTE", "SURESTE"]
        d[["Depa Venta", "Depa"]] = d.apply(
            lambda fila: pd.Series(
                self.centro_costos_rescates(
                    fila["Sucursal"], fila["Depa Venta"], fila["Depa"], fila["Centro de Costos"]
                )
            ),
            axis=1,
        )
        d.loc[(d["Sucursal"] == "Veracruz") & (d["Área"].str.contains("DAF")), ["Clasificacion Cliente", "Depa Venta", "Depa"]] =  ["DAF", "DAF", "DAF"]
        
        d[["Depa Venta", "Depa"]] = d.apply(
            lambda fila: pd.Series(self.obtener(fila["Vendedor"], fila["Sucursal"], fila["Depa Venta"], fila["Depa"])), 
            axis=1
        )

        columna_depaventa = d.pop("Depa Venta")
        columna_depa = d.pop("Depa")
        d.insert(
            22,
            "Departamento Venta",
            columna_depaventa
        )
        d.insert(
            23,
            "Depa",
            columna_depa
        )

        d["Columna_Fantasma"] = ""
        
        d["Area"] = "Null"
        area_mo_carroceria = ((d["Depa"].str.contains("Carroceria")) & (d["DepartamentoDetalle"] == "TALLER DE SERVICIO"))
        area_mo_servicio = ((d["Depa"].str.contains("Rescates")) | (d["Depa"].str.contains("Servicio")) | (d["Depa"].str.contains("SURESTE"))) & ((d["DepartamentoDetalle"] == "TALLER DE SERVICIO"))
        d.loc[area_mo_carroceria, "Area"] = "MO Carroceria"
        d.loc[area_mo_servicio, "Area"] = "MO Servicio"

        columnas_booleanas = d.select_dtypes(include=bool).columns.to_list()
        d[columnas_booleanas] = d[columnas_booleanas].astype(str)

        d.insert(10,"Fecha Movimiento",self.variables.date_movement_config_document(),allow_duplicates=False)
        d.insert(11,"Mes",self.variables.nombre_mes(),allow_duplicates=False)

        for column_name in d.columns:
            if "fecha" in column_name.lower():
                d = self.variables.global_date_format_america(d, column_name)
                d = self.variables.global_date_format_dmy_mexican(d, column_name)
            else:
                pass

        d.drop(
            [
                "Hora Docto.",
                "Fecha Cancelación",
                "Id. Paquete",
                "Paquete",
                "Descripción Paquete",
                "Cantidad Paquete",
                "Subtotal Paquete",
                "Saldo",
            ],
            axis=1,
            inplace=True
        )

        return d

    def unidad(self, valor):
        valor = str(valor)
        if (valor == ""):
            return ""
        elif (valor.isdigit()):
            return "UN-" + valor
        else:
            return "UN-F" + valor 
        
    def clasificacion_departamentos(self, sucursal):
        nombre_sucursal = sucursal.split(" ")[0]
        depa = f"Servicio {nombre_sucursal}"
        depa_venta = 'Servicio'
        return depa_venta, depa

    def obtener(self, vendedor, sucursal, depa_venta, depa):
        for index, fila in self.json_vendedores.iterrows():
            vendedor_actual = fila["Vendedor"]
            departamento_venta = fila["Depa_Venta"]
            departamento = fila["Depa"]
            sucursal_json = fila["Sucursal"]
            
            if vendedor_actual == vendedor and sucursal_json == sucursal:
                return departamento_venta, departamento
        
        return depa_venta, depa

    def centro_costos_rescates(self, sucursal, depa_venta, depa, valor_centro_costos):
        nombre_sucursal = sucursal.split(" ")[0]
        departamento_venta = "Rescates"
        departamento = f"{departamento_venta} {nombre_sucursal}"
        if "RESC" in valor_centro_costos:
            return departamento_venta, departamento
        else:
            return depa_venta, depa
        
class VentasServicio:
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
    
    def reporteVentasServicioMensual(self, nombre_archivo = None, df = None):
        nombreDocumento = nombre_archivo
        if df is None:
            ruta =self.variables.obtenerRutaDocumento(
                rutaBase=self.variables.ruta_Trabajos_kwe,
                nombreDocumento=nombreDocumento
            )
            if not os.path.exists(ruta):
                return
            self.logica_ventas_servicio(ruta = ruta, nombre_archivo = nombreDocumento, df = None)
        else:
            self.logica_ventas_servicio(ruta = None, nombre_archivo = nombre_archivo, df = df)
    
    def reporteVentasServicioCierre(self, nombre_archivo = None, df = None):
        nombreDocumento = nombre_archivo
        if df is None:
            ruta =self.variables.obtenerRutaDocumento(
                rutaBase=self.variables.ruta_Trabajos_kwe,
                nombreDocumento=nombreDocumento
            )
            if not os.path.exists(ruta):
                return
            self.logica_ventas_servicio(ruta = ruta, nombre_archivo = nombreDocumento, df = None)
        else:
            self.logica_ventas_servicio(ruta = None, nombre_archivo = nombre_archivo, df = df)
        
    def logica_ventas_servicio(self, ruta, nombre_archivo = None, df = None):
        if df is None:
            try:
                documento = pd.read_excel(ruta, sheet_name="Hoja2")
            except:
                documento = pd.read_excel(ruta, sheet_name=0)
        else:
            documento = df
            
        documento["Número Orden"] = documento["Número Orden"].apply(
            lambda x: "OS" if pd.isna(x) else f"OS{int(x)}"
        )
        documento["Unidad"] = documento["Unidad"].apply(
            lambda x: "UN-" if pd.isna(x) else f"UN-{str(x)}"
        )
        for column_name in documento.columns:
            if "fecha" in column_name.lower():
                documento = self.variables.global_date_format_america(documento, column_name)
                documento = self.variables.global_date_format_dmy_mexican(documento, column_name)
            else:
                pass
        columnas_booleanas = documento.select_dtypes(include=bool).columns.to_list()
        documento[columnas_booleanas] = documento[columnas_booleanas].astype(str)
        documento["Mes"] = self.variables.nombre_mes()
        documento["Año"] = self.variables.date_movement_config_document().year
        documento["Año"] = documento["Año"].astype(object)
        nombre_final = nombre_archivo
        self.variables.guardar_datos_dataframe(nombre_final, documento, self.concesionario)