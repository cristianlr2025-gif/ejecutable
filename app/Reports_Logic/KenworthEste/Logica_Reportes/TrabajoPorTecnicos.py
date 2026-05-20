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
    def ejecutarTrabajosPorTecnico(self):
        nombreDocumento ="TTF.xlsx"
        rutaDocumento = self.variables.obtenerRutaDocumento(
            rutaBase=self.variables.ruta_Trabajos_kwe,
            nombreDocumento=nombreDocumento
            )
        if os.path.exists(rutaDocumento):
            self.documentoTrabajosTecnicos(rutaDocumento)
        return
    def documentoTrabajosTecnicos(self, rutaDocumento = None):
        if rutaDocumento is None:
            return
        documento = pd.read_excel(rutaDocumento, sheet_name="Hoja2")
        documento = documento.replace(to_replace = ";", value = "_", regex = True)
        documento = documento.fillna("")
        columna_os = "OS" + documento["Número Orden"].astype(str)
        columna_un = "UN-" + documento["Serie Unidad"].astype(str)
        documento["Número Orden"] = columna_os
        documento["Serie Unidad"] = columna_un
        for column_name in documento.columns:
            if "fecha" in column_name.lower():
                documento = self.variables.global_date_format_america(documento, column_name)
                documentod = self.variables.global_date_format_dmy_mexican(documento, column_name)
            else:
                pass
        self.trabajosPorTecnico = documento
        self.comprobarExistenciaDeDataframe()
    def ejecutarServicioDetallado(self):
        servicio = ServicioDetallado().obtenerDocumentoServicioDetalladoTrabajosTecnicos()
        self.servicioUnicos = servicio[["Número Orden", "Depa"]].drop_duplicates("Número Orden")
        self.comprobarExistenciaDeDataframe()
    def fusionar(self):
        trabajosPorTecnico = self.trabajosPorTecnico.merge(self.servicioUnicos, on="Número Orden", how="left")
        self.variables.guardar_datos_dataframe("TrabajosTecnicos.xlsx", trabajosPorTecnico, self.concesionario)