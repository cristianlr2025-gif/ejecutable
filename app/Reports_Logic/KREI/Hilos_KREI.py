import os
import shutil
import traceback
from PyQt6.QtCore import QThread, pyqtSignal

# Importaciones de tu ecosistema KREI / KWESTE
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
        
        # Diccionario de mapeo de archivos y métodos de KenworthConnect
        diccionario_archivos = {
            "OSEKREI.xlsx"  : KenworthConnect().OrdenesServicioKREIKWESTE,
            "OSSKREI.xlsx"  : KenworthConnect().OrdenesServicioKREIKWSUR,
            "CEKREI.xlsx"   : KenworthConnect().CreditoKREIKWESTE,
            "CSKREI.xlsx"   : KenworthConnect().CreditoKREIKWSUR,
            "ICEKREI.xlsx"  : KenworthConnect().InventarioKREIKWESTE,
            "ICSKREI.xlsx"  : KenworthConnect().InventarioKREIKWSUR,
            "REKREI.xlsx"   : KenworthConnect().RefaccionesKREIKWESTE,
            "RSKREI.xlsx"   : KenworthConnect().RefaccionesKREIKWSUR,
            "SDEKREI.xlsx"  : KenworthConnect().ServicioDetalladoKREIKWESTE,
            "SDSKREI.xlsx"  : KenworthConnect().ServicioDetalladoKREIKWSUR,
            "RFEKREI.xlsx"  : KenworthConnect().ResultadosFinancierosEsteKREI,
            "RFSKREI.xlsx"  : KenworthConnect().ResultadosFinancierosSurKREI,
            "CDSKREI.xlsx"  : KenworthConnect().ComprasDetalladoSurKREI
        }
        
        while True:
            carpeta_de_trabajos = os.listdir(self.variables.ruta_Trabajos_krei)
            if not carpeta_de_trabajos:
                self.signalNombreArchivo.emit("")
                return
            else:
                for nombre_archivo in carpeta_de_trabajos:
                    if nombre_archivo in diccionario_archivos:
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
                for x, i in enumerate(array_errores, 1):
                    mensaje += f'{x}.-{i}\n'
                
                if self.mensaje_del_error is not None:
                    self.signalDocumentosErroneos.emit(mensaje, self.mensaje_del_error)
                else:
                    self.signalDocumentosErroneos.emit(mensaje, None)
                continue
                
            self.signalShowTrabajos.emit()
            self.signalShowProcesados.emit()

    def Comprobacion_Originales(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_krei, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_original_krei, file_name)
        if os.path.exists(destino_archivoOriginal):
            os.remove(destino_archivoOriginal)
        shutil.move(ruta_origen, self.variables.ruta_original_krei)

    def Comprobacion_Errores(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_krei, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_errores_krei, file_name)
        if os.path.exists(destino_archivoOriginal):
            os.remove(destino_archivoOriginal)
        shutil.move(ruta_origen, self.variables.ruta_errores_krei)