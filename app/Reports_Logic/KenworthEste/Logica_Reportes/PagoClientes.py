# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class PagoClientes(Variables):
    def __init__(self, nombre_archivo = None, df = None):
        super().__init__()
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        self.ruta = self.variables.customerPaymentGoals
        

        self.columnas_objetivo = []
        self.objetivos = pd.DataFrame()
        self.nombre_doc = nombre_archivo

        if  df is None:
            path = os.path.join(self.variables.ruta_Trabajos_kwe,self.nombre_doc)
            try:
                df = pd.read_excel(path, sheet_name='Hoja2')
            except:
                df = pd.read_excel(path, sheet_name=0)
        else:
            df = df
        df = df.replace(to_replace=';', value='-', regex=True)
        df.drop({'Hora Pago', 'Referencia', 'Días Plazo', 'DocumentoMSC', 'Observaciones Pago', 'Referencia Forma de Pago', 'Sucursal Responsable', 'Folio Interno Factura'}, axis=1, inplace=True)
        df = df.rename(columns={'Tipo Docto.':'Tipo Docto'})

        df.columns = df.columns.str.replace(' ', '_')

        df.insert(
            loc=4,
            column='Fecha_Movimiento',
            value=self.variables.date_movement_config_document(),
            allow_duplicates=True
        )
        df.insert(
            loc=5,
            column='Mes',
            value= self.variables.nombre_mes(),
            allow_duplicates=True
        )

        for i in df.columns:
            nombre_columna = i
            if (df[nombre_columna].dtypes == "object") and (nombre_columna == "Usuario_Aplicó"):
                self.objetivos[nombre_columna] = ['DANIA VARGAS ROSAS']
            elif (df[nombre_columna].dtypes == "object") and (nombre_columna == "Vendedor"):
                self.objetivos[nombre_columna] = ['Objetivo KWESTE']
            elif (df[nombre_columna].dtypes == "int64"):
                self.objetivos[nombre_columna] = ['0']
            elif (df[nombre_columna].dtypes == "float64"):
                self.objetivos[nombre_columna] = ['0.0']
            elif (nombre_columna == "Mes"):
                self.objetivos[nombre_columna] = self.variables.nombre_mes()
            elif (df[nombre_columna].dtypes == "datetime64[ns]") and (nombre_columna == "Fecha_Pago") or (nombre_columna == "Fecha_Movimiento"):
                self.objetivos[nombre_columna] = [self.variables.date_movement_config_document()]
            else:
                self.objetivos[nombre_columna] = ['']
                
        
        DataFrameConObjetivo = pd.concat([df, self.objetivos], join="inner")

        for column_name in DataFrameConObjetivo.columns:
                if "fecha" in column_name.lower():
                    DataFrameConObjetivo = self.variables.global_date_format_america(DataFrameConObjetivo, column_name)
                    DataFrameConObjetivo = self.variables.global_date_format_dmy_mexican(DataFrameConObjetivo, column_name)
                else:
                    pass
        
        for dato in DataFrameConObjetivo['CuentaBancaria']:
            try:
                if (dato.isdigit() == True ):
                    continue
                else:
                    DataFrameConObjetivo['CuentaBancaria'] = DataFrameConObjetivo['CuentaBancaria'].replace(dato,0)
            except:
                pass

        DataFrameConObjetivo["Motivo_Cancelación"] = ""
        

        columnas_bol=DataFrameConObjetivo.select_dtypes(include=bool).columns.tolist()
        DataFrameConObjetivo[columnas_bol] = DataFrameConObjetivo[columnas_bol].astype(str)

        DataFrameConObjetivo.columns = DataFrameConObjetivo.columns.str.replace(' ', '_')
        df_completo = DataFrameConObjetivo.query("~(Tipo_Docto == ['Factura de Egreso', 'Facturas de Activo Fijo'])")

        
        if os.path.exists(self.ruta):
            try:
                df_json = pd.read_json(self.ruta)
                for indice, fila in df_json.iterrows():
                    sucursal_json = fila["nombre"]
                    objetivo_json = fila["objetivo"]
                    if sucursal_json in df_completo["Sucursal_Factura"].values.tolist():
                        df_completo.loc[df_completo["Sucursal_Factura"] == sucursal_json, "Objetivos"] = objetivo_json
                    elif sucursal_json in df_completo["Vendedor"].values.tolist():
                        df_completo.loc[df_completo["Vendedor"] == sucursal_json, "Objetivos"] = objetivo_json
                    else:
                        pass
            except:
                pass

        df_completo["Area"] = "Pago Clientes"

        self.variables.guardar_datos_dataframe(self.nombre_doc, df_completo, self.concesionario)
