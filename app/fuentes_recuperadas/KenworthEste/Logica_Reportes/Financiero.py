# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios
class ResultadosFinancieros(Variables):
    def __init__(self, nombre_archivo = None, df = None):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        self.nombre_doc = nombre_archivo
            
        columnas = [
            "Sucursal",
            "Numarticulo",
            "idCliente",
            "NomDepto",
            "CondicionUnidad",
            "NombreCte",
            "idClienteAsignatario",
            "NombreCteAsignatario",
            "Vendedor",
            "NumCategoria",
            "Modelo",
            "cantidad",
            "Venta",
            "NC_Bonif",
            "VentasNetas",
            "CostoTotal",
            "UtilidadBruta",
            "Compras",
            "VtasInternas",
            "NCreddeProv",
            "NCargodeProv",
            "ProvNCargoCargo",
            "ProvNCargoAbono",
            "ProvNCredCargo",
            "ProvNCredAbono",
            "NotaCargoCte"
        ]
        if df is None:
            path = os.path.join(self.variables.ruta_Trabajos_kwe,self.nombre_doc)
            try:
                df = pd.read_excel(path, sheet_name='Hoja2', dtype={'Numarticulo': str})
            except:
                df = pd.read_excel(path, sheet_name=0, dtype={'Numarticulo': str})
        else:
            df = df
            
        df = df.replace(to_replace=';', value='-', regex=True)
        df.columns = df.columns.str.replace(" ", "_")
        
        df_funcional = df[df["cantidad"] == 1].shape[0]
        
        if df_funcional <=0:
            return
        pivot = pd.pivot_table(df,
                        index=['Numarticulo', 'Modelo', 'Sucursal', 'idCliente', 'NombreCte', 'idClienteAsignatario', 'NombreCteAsignatario', 'NumCategoria'],
                        values=['cantidad', 'Venta', 'NC_Bonif', 'VentasNetas', 'CostoTotal', 'UtilidadBruta', 'Compras', 'VtasInternas', 'NCreddeProv', 'NCargodeProv', 'ProvNCargoCargo', 'ProvNCargoAbono', 'ProvNCredCargo', 'ProvNCredAbono', 'NotaCargoCte', 'CondicionUnidad', 'NomDepto', 'Vendedor'],
                        aggfunc='sum'
                        )
        
        pivot.reset_index(inplace=True)
        
        pivot = pivot.query("cantidad != 0")
        
        numarticulos_con_cantidades_negativas = pivot[pivot['cantidad'] < 0]['Numarticulo'].unique()

        pivot = pivot[~pivot['Numarticulo'].isin(numarticulos_con_cantidades_negativas)]
        

        pivot.insert(
            loc = 15,
            column = "Margen(%)",
            value = pivot["UtilidadBruta"] / pivot["VentasNetas"],
            allow_duplicates=False
        )
        departamento = pivot["CondicionUnidad"].apply(lambda x: self.obtenerDepartamento(x))
        col_numero_articulo = "CH-" + pivot["Numarticulo"]
        col_modelo = "AM" + pivot["Modelo"].map(str)

        pivot["Numarticulo"] = col_numero_articulo
        pivot["Modelo"] = col_modelo

        pivot["Fecha"] = self.variables.date_movement_config_document()
        pivot["Ciudad"] = ""
        pivot["Estado"] = ""
        pivot["Status"] = ""
        pivot["SucursalMap"] = ""
        pivot["Mes"] = self.variables.nombre_mes()
        pivot["Latitud_fantasma"] = ""
        pivot["Longitud_fantasma"] = ""
        pivot["Latitud"] = ""
        pivot["Longitud"] = ""


        pivot.insert(
            loc = 0,
            column = "Categoria",
            value = "Facturacion",
            allow_duplicates = False
        )

        pivot.insert(
            loc = 1,
            column = "Area",
            value = departamento,
            allow_duplicates = False
        )

        pivot.insert(
            loc = 2,
            column = "Departamento",
            value = pivot["Area"].str.upper(),
            allow_duplicates = False
        )
        
        pivot.insert(
            loc = 4,
            column = "Fecha Vta",
            value = "",
            allow_duplicates = False
        )
        
        pivot.insert(
            loc = 5,
            column = "Zona Vta",
            value = "",
            allow_duplicates = False
        )
        
        for column_name in pivot.columns:
            if "fecha" in column_name.lower():
                pivot = self.variables.global_date_format_america(pivot, column_name)
                pivot = self.variables.global_date_format_dmy_mexican(pivot, column_name)
            else:
                pass

        columnas_bol=pivot.select_dtypes(include=bool).columns.tolist()
        pivot[columnas_bol] = pivot[columnas_bol].astype(str)
        
        pivot.drop(['NomDepto', 'CondicionUnidad'], axis=1, inplace=True)
        pivot["EstadoFacturacion"] = "Facturacion"
        
        pivot = pivot[[
                    'EstadoFacturacion', 
                    'Area', 
                    'Departamento', 
                    'Numarticulo', 
                    'Fecha Vta', 
                    'Zona Vta', 
                    'idCliente', 
                    'NombreCte', 
                    'idClienteAsignatario', 
                    'NombreCteAsignatario', 
                    'NumCategoria', 
                    'Modelo', 
                    'Sucursal', 
                    'cantidad', 
                    'Venta', 
                    'NC_Bonif', 
                    'VentasNetas', 
                    'CostoTotal', 
                    'Margen(%)', 
                    'UtilidadBruta', 
                    'Compras', 
                    'VtasInternas', 
                    'NCreddeProv', 
                    'NCargodeProv', 
                    'ProvNCargoCargo', 
                    'ProvNCargoAbono', 
                    'ProvNCredCargo', 
                    'ProvNCredAbono', 
                    'NotaCargoCte', 
                    'Vendedor', 
                    'Fecha', 
                    'Ciudad', 
                    'Estado', 
                    'Status',
                    'Latitud_fantasma',
                    'Longitud_fantasma',
                    'Mes', 
                    'SucursalMap',
                    'Latitud', 
                    'Longitud'
                       ]]
        
        documento = self.cambioNombreSucursal(documento=pivot)
        documento = self.asignarZonaVenta(documento=documento)
        documento = self.asignarLocalizacion(documento=documento)

        self.variables.guardar_datos_dataframe(self.nombre_doc, documento, self.concesionario)
        
    def obtenerDepartamento(self, valor):
            if (valor.lower() == "usado"):
                return "Venta de Unidades Usadas"
            else:
                return "Venta de Unidades Nuevas"

    def cambioNombreSucursal(self, documento):
        if documento.empty: return
        documento["Sucursal"] = documento["Sucursal"].replace("Venta Parada", "Matriz Cordoba", regex= True)
        documento["Sucursal"] = documento["Sucursal"].replace("Chiapas", "Tuxtla1", regex= True)
        return documento
    
    def asignarZonaVenta(self, documento):
        if documento.empty: return
        documento.loc[(documento["Sucursal"] == "Veracruz"), "Zona Vta"] = "Veracruz/Xalapa"
        documento.loc[(documento["Sucursal"] == "Villahermosa"), "Zona Vta"] = "Villa/Coatza/Campeche"
        documento.loc[(documento["Sucursal"] == "Coatzacoalcos"), "Zona Vta"] = "Villa/Coatza/Campeche"
        documento.loc[(documento["Sucursal"] == "Merida"), "Zona Vta"] = "Merida/Quintana Roo"
        documento.loc[(documento["Sucursal"] == "Tuxtla1"), "Zona Vta"] = "Tuxtla Gutierrez"
        documento.loc[(documento["Sucursal"] == "Trebol"), "Zona Vta"] = "Cordoba/Orizaba"
        documento.loc[(documento["Sucursal"] == "Matriz Cordoba"), "Zona Vta"] = "Cordoba/Orizaba"
        documento.loc[(documento["Sucursal"] == "Tehuacan"), "Zona Vta"] = "Tehuacan/Oaxaca"
        documento.loc[(documento["Sucursal"] == "Oaxaca"), "Zona Vta"] = "Tehuacan/Oaxaca"
        return documento
    
    def asignarLocalizacion(self, documento):
        localidades = os.path.join(self.variables.help_directory, "clientes_financiero.json")
        coordenadas = os.path.join(self.variables.help_directory, "coordenadas_financiero.json")
        documentoLocalidades = pd.read_json(localidades)
        documentoCoordenadas = pd.read_json(coordenadas)
        documento = documento.merge(
            documentoLocalidades,  
            on='NombreCteAsignatario', 
            how='left'
        )
        documento["Ciudad_x"] = documento["Ciudad_y"]
        documento["Estado_x"] = documento["Estado_y"]
        documento.drop(["Ciudad_y", "Estado_y"], axis=1, inplace=True)
        documento = documento.merge(
            documentoCoordenadas,
            on='Sucursal', 
            how='left'
        )
        documento["SucursalMap_x"] = documento["SucursalMap_y"]
        documento["Latitud_x"] = documento["Latitud_y"]
        documento["Longitud_x"] = documento["Longitud_y"]
        documento.drop(["id","SucursalMap_y", "Latitud_y", "Longitud_y"], axis=1, inplace=True)
        
        return documento