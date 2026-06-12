"""
DESARROLLADOR
LUIS A. PEREZ
"""
import os
import shutil
import traceback
from PyQt6.QtCore import QThread, pyqtSignal
from ..globalModulesShare.ContenedorVariables import Variables
from .KenworthConnect import KenworthConnect

class trabajohilo(QThread):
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
            "SVR.xlsx" : KenworthConnect().SalidasEnVale,
            "RR.xlsx" : KenworthConnect().Refacciones,
            "OSR.xlsx" : KenworthConnect().OrdenesDeServicio,
            "SDR.xlsx" : KenworthConnect().ServicioDetallado,
            "BOR.xlsx" : KenworthConnect().BackOrder,
            "CDR.xlsx" : KenworthConnect().ComprasDetallado,
            "CR.xlsx" : KenworthConnect().Credito,
            "TER.xlsx" : KenworthConnect().TrabajosPorEstado,
            "PCR.xlsx" : KenworthConnect().PagosClientes,
            "ICR.xlsx" : KenworthConnect().InventarioCosteado,
            "IUR.xlsx" : KenworthConnect().InventarioDeUnidades,
            "RFR.xlsx" : KenworthConnect().ResultadosFinancieros,
            "AMR.xlsx" : KenworthConnect().ContabilidadConector,
            "VPNLM.xls" : KenworthConnect().VentasPerdidasNuevoLaredoMatriz,
            "VPR.xls" : KenworthConnect().VentasPerdidasReynosa,
            "VPM.xls" : KenworthConnect().VentasPerdidasMatamoros,
            "VPPN.xls" : KenworthConnect().VentasPerdidasPiedrasNegras,
            "VPNLA.xls" : KenworthConnect().VentasPerdidasNuevoLaredoAeropuerto,
            "VPPR.xls" : KenworthConnect().VentasPerdidasPozaRica,
            "VPVH.xls" : KenworthConnect().VentasPerdidasValleHermoso,
            "VPTRPN.xls" : KenworthConnect().VentasPerdidasTrpNava,
            "VPTRPR.xls" : KenworthConnect().VentasPerdidasTrpReynosa,
            "VPTRPNL.xls" : KenworthConnect().VentasPerdidasTrpNuevoLaredo,
            "VPTRPA.xls" : KenworthConnect().VentasPerdidasTrpAcuña,
            "VSR.xlsx": KenworthConnect().VentasServicio
        }
        while True:
            carpeta_de_trabajos = os.listdir(self.variables.ruta_Trabajos_kwrb)
            if not carpeta_de_trabajos:
                nombre_documento = ""
                self.signalNombreArchivo.emit(nombre_documento)
                self.signal.emit()  # Envía la señal de término cuando la cola esté vacía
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
                        array_errores.append(nombre_archivo)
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
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwrb, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_original_kwrb, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_original_kwrb)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_original_kwrb)
    
    def Comprobacion_Errores(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwrb, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_errores_kwrb, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_errores_kwrb)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_errores_kwrb)