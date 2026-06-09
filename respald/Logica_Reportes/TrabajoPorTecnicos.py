# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from .ServicioDetallado import ServicioDetallado
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios
class TrabajosPorTecnicosController:
    def __init__(self):
        self.servicioUnicos = None
        self.trabajosPorTecnico = None
        self.variables = Variables()
        self.concesionario = Concesionarios().concesionarioEste
    def comprobarExistenciaDeDataframe(self):
        if self.servicioUnicos is None or self.trabajosPorTecnico is None:
            return
        self.fusionar()
        
    def ejecutarTrabajosPorTecnico(self, nombre_archivo = None, df = None):
        nombreDocumento = nombre_archivo
        if df is None:
            rutaDocumento = self.variables.obtenerRutaDocumento(
                rutaBase=self.variables.ruta_Trabajos_kwe,
                nombreDocumento=nombreDocumento
                )
            if os.path.exists(rutaDocumento):
                self.documentoTrabajosTecnicos(rutaDocumento = rutaDocumento, nombre_archivo = nombreDocumento, df = None)
        else:
            self.documentoTrabajosTecnicos(rutaDocumento = None, nombre_archivo = nombreDocumento, df = df)
        return
    
    def documentoTrabajosTecnicos(self, rutaDocumento = None, nombre_archivo = None, df = None):
        if rutaDocumento is None:
            return
        if df is None:
            documento = pd.read_excel(rutaDocumento, sheet_name="Hoja2")
        else:
            documento = df
        documento = documento.replace(to_replace = ";", value = "_", regex = True)
        documento = documento.fillna("")
        columna_os = "OS" + documento["Número Orden"].astype(str)
        columna_un = "UN-" + documento["Serie Unidad"].astype(str)
        documento["Número Orden"] = columna_os
        documento["Serie Unidad"] = columna_un
        for column_name in documento.columns:
            if "fecha" in column_name.lower():
                documento = self.variables.global_date_format_america(documento, column_name)
                documento = self.variables.global_date_format_dmy_mexican(documento, column_name)
            else:
                pass
        self.trabajosPorTecnico = documento
        self.comprobarExistenciaDeDataframe()
        
    def ejecutarServicioDetallado(self, nombre_archivo = None, df = None):
        servicio = ServicioDetallado().obtenerDocumentoServicioDetalladoTrabajosTecnicos(nombre_archivo = nombre_archivo, df = df)
        self.servicioUnicos = servicio[["Número Orden", "Depa"]].drop_duplicates("Número Orden")
        self.comprobarExistenciaDeDataframe()
    
    def fusionar(self):
        trabajosPorTecnico = self.trabajosPorTecnico.merge(self.servicioUnicos, on="Número Orden", how="left")
        self.variables.guardar_datos_dataframe("TrabajosTecnicos.xlsx", trabajosPorTecnico, self.concesionario)