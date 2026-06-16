import os
import shutil
import traceback
from PyQt6.QtCore import QThread, pyqtSignal
from ..globalModulesShare.ContenedorVariables import Variables
from .Kenworth_Connect import KenworthConnect

class Hilo_sonora(QThread):
    signal = pyqtSignal()
    signalDocumentosErroneos = pyqtSignal(str, str)
    signalShowTrabajos = pyqtSignal()
    signalShowProcesados = pyqtSignal()
    signalNombreArchivo = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.variables = Variables()
        self.mensaje_del_error = None

    def run(self):
        array_errores = []
        diccionario_archivos = {
            "CS.xlsx" : KenworthConnect().Credito,
            "SVS.xlsx" : KenworthConnect().SalidaEnVale,
            "RS.xlsx" : KenworthConnect().Refacciones,
            "PCS.xlsx" : KenworthConnect().PagoDeClientes,
            "ICS.xlsx" : KenworthConnect().InventarioCosteadoAndInventarioPorDia,
            "OSS.xlsx" : KenworthConnect().OrdenesDeServicio,
            "TES.xlsx" : KenworthConnect().TrabajosPorEstado,
            "IUS.xlsx" : KenworthConnect().InventarioDeUnidades,
            "RFS.xlsx" : KenworthConnect().ResultadosFinancieros,
            "CDS.xlsx" : KenworthConnect().Compras,
            "BOS.xlsx" : KenworthConnect().BackOrder,
            "SDS.xlsx" : KenworthConnect().ServicioDetallado,
            "VSS.xlsx" : KenworthConnect().VentasServicio
        }
        while True:
            carpeta_de_trabajos = os.listdir(self.variables.ruta_Trabajos_kwsonora)
            if not carpeta_de_trabajos:
                nombre_documento = ""
                self.signalNombreArchivo.emit(nombre_documento)
                return
            else:
                for nombre_archivo in carpeta_de_trabajos:
                    if (nombre_archivo in diccionario_archivos):
                        try:
                            self.signalNombreArchivo.emit(nombre_archivo)
                            Metodo = diccionario_archivos[nombre_archivo]
                            Metodo()
                            self.Comprobacion_Originales(nombre_archivo)
                            self.signalShowTrabajos.emit()
                            self.signalShowProcesados.emit()
                        except Exception as e:
                            array_errores.append(nombre_archivo)
                            self.Comprobacion_Errores(nombre_archivo)
                            self.mensaje_del_error = traceback.format_exc()
                            self.signalShowTrabajos.emit()
                            self.signalShowProcesados.emit()
                            continue
                    else:
                        nombre_archivo_error = nombre_archivo
                        array_errores.append(nombre_archivo_error)
                        self.Comprobacion_Errores(nombre_archivo)
                        self.signalShowTrabajos.emit()
                        self.signalShowProcesados.emit()
                        continue
                self.signalShowTrabajos.emit()
                self.signalShowProcesados.emit()
            if array_errores:
                mensaje = ""
                x = 1
                for i in array_errores:
                    mensaje += f'{x}.-{i}\n'
                    x += 1
                if self.mensaje_del_error is not None:
                    self.signalDocumentosErroneos.emit(mensaje, self.mensaje_del_error)
                else:
                    self.signalDocumentosErroneos.emit(mensaje, None)
                continue
            self.signalShowTrabajos.emit()
            self.signalShowProcesados.emit()

    def Comprobacion_Originales(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwsonora, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_original_kwsonora, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_original_kwsonora)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_original_kwsonora)

    def Comprobacion_Errores(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwsonora, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_errores_kwsonora, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_errores_kwsonora)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_errores_kwsonora)