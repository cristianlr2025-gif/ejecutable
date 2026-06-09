# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from datetime import *
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class Compras(Variables):
    def __init__(self, nombre_archivo = None, df = None):
        super().__init__()
        self.variables = Variables()
        self.concesionario = Concesionarios().concesionarioEste
        self.nombre_doc = nombre_archivo
        if df is None:
            path = os.path.join(self.variables.ruta_Trabajos_kwe, self.nombre_doc)
            try:
                df = pd.read_excel(path, sheet_name='Hoja2')
            except:
                df = pd.read_excel(path, sheet_name=0)
        else:
            df = df
        df = df.replace(to_replace=';', value='-', regex=True)

        df2 = df.copy()
        
        # Aseguramos que Fecha_Hoy sea datetime desde el inicio
        df2["Fecha_Hoy"] = pd.to_datetime(self.variables.date_movement_config_document(), errors='coerce')

        # Formateo y conversión de columnas de fecha
        for column_name in df2.columns:
            if "fecha" in column_name.lower():
                df2 = self.variables.global_date_format_america(df2, column_name)

        # Operaciones matemáticas (Soportan NaT sin romperse)
        antiguedad = (df2['Fecha Captura'] - df2['Fecha Docto.'])
        antiguedad_factura = (df2['Fecha_Hoy'] - df2['Fecha Docto.'])

        # Inserción de columnas
        df2.insert(loc=5, column='Antigüedad', value=antiguedad, allow_duplicates=False)
        df2.insert(loc=6, column='Antigüedad Fact', value=antiguedad_factura, allow_duplicates=False)

        # Conversión a días numéricos y limpieza de NaT
        # Usamos .dt.days y luego fillna(0) para que los errores de fecha sean 0 días
        df2["Antigüedad"] = df2["Antigüedad"].dt.days.fillna(0).astype(int).clip(lower=0)
        df2["Antigüedad Fact"] = df2["Antigüedad Fact"].dt.days.fillna(0).astype(int).clip(lower=0)

        # Manejo del Mes (Evitando el error de strftime con NaT)
        # Si x es NaT, el lambda devuelve una cadena vacía
        df2["Mes"] = df2["Fecha Docto."].apply(
            lambda x: self.variables.nombre_mes_base_columna(x) if pd.notna(x) else ""
        )

        # Limpieza final
        df2.drop(['Folio', 'Fecha_Hoy'], axis=1, inplace=True)
        
        columnas_bol = df2.select_dtypes(include=bool).columns.tolist()
        df2[columnas_bol] = df2[columnas_bol].astype(str)
    
        # Formato de salida para las fechas
        for column_name in df2.columns:
            if "fecha" in column_name.lower():
                df2 = self.variables.global_date_format_dmy_mexican(df2, column_name)
        
        self.variables.guardar_datos_dataframe(self.nombre_doc, df2, self.concesionario)