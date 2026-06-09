# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import sys
import os
import shutil
from webbrowser import *
from ..globalModulesShare.resources import *
from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import *
from PyQt6.QtGui import QIcon, QPixmap, QBrush, QColor
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from ..globalModulesShare.ContenedorVariables import Variables
from ..globalModulesShare.Inicio_FechaMovimiento import *
from .KenworthConnect import *
from ..globalModulesShare.InicialClassObjetivos import *
from ..ventanaspy.V_ProcesadorGeneral import Ui_V_ProcesadorGeneral
from ..globalModulesShare.Home_rutas import *
from .Controller.FuncionesBalanzaComprobacionContabilidad import *
from ..globalModulesShare.mensajes_alertas import Mensajes_Alertas
from ..globalModulesShare.icono import *
from ..globalModulesShare.documentos_json import *
import subprocess
import traceback

class VContabilidadKWESTE(QMainWindow):
    closed = pyqtSignal()
    CREAR_JSON_CODIGOS_BCC = pyqtSignal()
    def __init__(self):
        super(VContabilidadKWESTE,self).__init__()
        self.variables = Variables()
        self.ui = Ui_V_ProcesadorGeneral()
        self.ui.setupUi(self)
        Icon_Cerrar = QIcon(":/Source/Icon_Close.png")
        Icon_Minimizar = QIcon(":/Source/Icon_Minimize.png")
        Icon_Help = QIcon(":/Source/Icon_Help.png")
        Icon_Delete = QIcon(":/Source/Icon_Delete.png")
        Icon_Proccess = QIcon(":/Source/Icon_Proccess.png")
        Icon_Upload = QIcon(":/Source/Icon_Upload.png")
        self.setWindowIcon(QIcon(":/Source/LOGO_KREI_3.ico"))
        _translate = QtCore.QCoreApplication.translate
        self.ui.lblLogo.setText(_translate("VentanaProcesador", 
    "<html><head/><body><p align=\"center\"><span style=\"font-size:14pt; font-weight:700;\">CONTABILIDAD </span>"
    "<img src=\":/Source/IconContabilidad.png\" width=\"40\" height=\"35\"/></p></body></html>"))
        self.setWindowTitle("CONTABILIDAD")
        self.Creacion_Carpetas()
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        
        self.ui.btc_btc_Cerrar.setIcon(Icon_Cerrar)
        self.ui.btc_btc_Minimizar.setIcon(Icon_Minimizar)
        self.ui.btn_btn_Ayuda.setIcon(Icon_Help)
        self.ui.btn_btn_Eliminar.setIcon(Icon_Delete)
        self.ui.btn_btn_Eliminar.setIconSize(QtCore.QSize(24, 24))
        self.ui.btn_btn_Comenzar.setIcon(Icon_Proccess)
        self.ui.btn_btn_Comenzar.setIconSize(QtCore.QSize(24, 24))
        self.ui.btn_btn_Subir.setIcon(Icon_Upload)
        self.ui.btn_btn_Subir.setIconSize(QtCore.QSize(24, 24))
        self.Hilo = trabajohilo()
        self.ui.btn_btn_Subir.clicked.connect(self.Cargar)
        self.ui.btn_btn_Comenzar.clicked.connect(self.ComenzarProceso)
        self.ui.btn_btn_Eliminar.clicked.connect(self.RemoveProcessed)
        self.ui.btn_btn_Ayuda.clicked.connect(self.Ayuda)
        self.ui.btc_btc_Cerrar.clicked.connect(self.Cerrar)
        self.ui.btc_btc_Minimizar.clicked.connect(self.Minimizar)
        self.ui.btn_btn_Errores.clicked.connect(self.abrir_ruta_errores)
        self.ui.btn_btn_Originales.clicked.connect(self.abrir_ruta_originales)
        self.ui.btn_btn_Procesados.clicked.connect(self.abrir_ruta_procesados)
        self.CREAR_JSON_CODIGOS_BCC.connect(self.comprobar_existencia_archivos_configuracion)
        
        self.menu = QMenuBar()
        self.menu_documento = self.menu.addMenu("Opciones")
        self.ui.actionFechaMovimiento.triggered.connect(self.FechaMovimiento)
        self.ui.actionCodigosCuentas.triggered.connect(self.CodigosCuentas)
        self.ui.actionDireccionesDeEnvio.triggered.connect(self.direcciones_envio)
        

        self.Hilo.signal.connect(self.mensajeTrabajoTerminado)
        self.Hilo.signalDocumentosErroneos.connect(self.mensajeArchivoErroneo)
        self.Hilo.signalNombreArchivo.connect(self.nombreArchivoTrabajando)
        self.Hilo.signalShowTrabajos.connect(self.Show_Data_Trabajos)
        self.Hilo.signalShowProcesados.connect(self.Show_Data_Procesado)
        

        
        self.variables.actualizar_fecha_movimiento()
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
        
    
    def closeEvent(self, event):
        super().closeEvent(event)
        self.closed.emit()

    def Aceptar_callback(self, clicked=False):
        pass
    
    def Ayuda_callback(self, clicked=False):
        open_new(self.variables.pdf_contabilidad)
        
    def CodigosCuentas(self):
        self.v_CodigosCuentas = FuncionesBComprobacionContabilidad()
        self.CREAR_JSON_CODIGOS_BCC.emit()
        self.v_CodigosCuentas.MOSTRAR_DATOS_EXISTENTES.connect(self.v_CodigosCuentas.mostrar_datos_cuentas)
        self.v_CodigosCuentas.MOSTRAR_DATOS_EXISTENTES.emit()
        self.v_CodigosCuentas.show()

    def comprobar_existencia_archivos_configuracion(self):
        creacion_json(self.variables.help_directory,self.variables.codigos_cuentas_balanza_comprobacion_contabilidad_kweste, None).comprobar_existencia
        
    def direcciones_envio(self):
        self.ventana_rutas = rutas()
        self.ventana_rutas.show()

    def FechaMovimiento(self):
        self.ventana_obj = Home_DateMovement()
        self.ventana_obj.show()

    def abrir_ruta_errores(self, clicked=False):
        self.Creacion_Carpetas()
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        file_path, _ = QFileDialog.getOpenFileNames(self, 'Abrir Archivo Excel', self.variables.ruta_errores_kwe, 'Excel Archivos (*.xlsx);; CSV Archivos (*.csv)',options=options)
        
        if file_path:
            try:
                for path in file_path:
                    subprocess.Popen(['start', 'excel', path], shell=True)
            except Exception as e:
                Mensajes_Alertas(
                    "Error",
                    f"Error al abrir el documento.\n{e}",
                    QMessageBox.Icon.Warning,
                    None,
                    botones=[
                        ("Aceptar", self.Aceptar_callback)
                    ]
                ).mostrar
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    def abrir_ruta_originales(self, clicked=False):
        self.Creacion_Carpetas()
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        file_path, _ = QFileDialog.getOpenFileNames(self, 'Abrir Archivo Excel', self.variables.ruta_original_kwe, 'Excel Archivos (*.xlsx);; CSV Archivos (*.csv)',options=options)
        
        if file_path:
            try:
                for path in file_path:
                    subprocess.Popen(['start', 'excel', path], shell=True)
            except Exception as e:
                Mensajes_Alertas(
                    "Error",
                    f"Error al abrir el documento.\n{e}",
                    QMessageBox.Icon.Warning,
                    None,
                    botones=[
                        ("Aceptar", self.Aceptar_callback)
                    ]
                ).mostrar
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    def abrir_ruta_procesados(self, clicked=False):
        self.Creacion_Carpetas()
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        file_path, _ = QFileDialog.getOpenFileNames(self, 'Abrir Archivo Excel', self.variables.ruta_exitosos_kwe, 'Excel Archivos (*.xlsx);; CSV Archivos (*.csv)',options=options)
        
        if file_path:
            try:
                for path in file_path:
                    subprocess.Popen(['start', 'excel', path], shell=True)
            except Exception as e:
                Mensajes_Alertas(
                    "Error",
                    f"Error al abrir el documento.\n{e}",
                    QMessageBox.Icon.Warning,
                    None,
                    botones=[
                        ("Aceptar", self.Aceptar_callback)
                    ]
                ).mostrar

        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    def mensajeTrabajoTerminado(self):
        Mensajes_Alertas(
            "Trabajos Terminados",
            "Todos los trabajos que se comenzaron fueron insertados por el proceso lógico del sistema.",
            QMessageBox.Icon.Information,
            None,
            botones=[
                ("Aceptar", self.Aceptar_callback)
            ]
        ).mostrar
        textoVacio =""
        self.nombreArchivoTrabajando(textoVacio)
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def mensajeArchivoErroneo(self, mensaje, detalle = None):
        if detalle is None:
            Mensajes_Alertas(
                "Errores durante el proceso",
                f'Los documentos que no se lograron procesar son:\n{mensaje}\nLa ruta de los errores es:\n {self.variables.ruta_errores_kwe}',
                QMessageBox.Icon.Critical,
                f"Cuando el sistema muestra un error como este, existen algunos factores que se tienen que tomar en cuenta:\n1.- El nombre del documento no tiene la nomenclatura correcta.\n2.- El documento original no contiene las columnas a trabajar o su contendo es incorrecto.\n3.- EL documento no es el correcto o esta corrupto.",
                botones=[
                    ("Aceptar", self.Aceptar_callback)
                ]
            ).mostrar
        else:
            Mensajes_Alertas(
                "Errores durante el proceso",
                f'Los documentos que no se lograron procesar son:\n{mensaje}\nLa ruta de los errores es:\n {self.variables.ruta_errores_kwe}',
                QMessageBox.Icon.Critical,
                f"Cuando el sistema muestra un error como este, existen algunos factores que se tienen que tomar en cuenta:\n1.- El nombre del documento no tiene la nomenclatura correcta.\n2.- El documento original no contiene las columnas a trabajar o su contendo es incorrecto.\n3.- EL documento no es el correcto o esta corrupto.\nDetalles del error:\n{detalle}",
                botones=[
                    ("Aceptar", self.Aceptar_callback)
                ]
            ).mostrar
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def nombreArchivoTrabajando(self, nombre):
        if (nombre != ""):
            self.ui.lbl_TrabajandoCon.setText(f'Trabajando Con:')
            self.ui.lbl_NombreReporte.setText(f'{nombre}')
        else:
            self.ui.lbl_TrabajandoCon.setText(f'TERMINADO')
            self.ui.lbl_NombreReporte.setText(f'')
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    def mousePressEvent(self, event):
        if event.buttons() & Qt.MouseButton.LeftButton:
            self.drag_start_position = event.globalPosition() - QPointF(self.pos())
    
    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.MouseButton.LeftButton:
            if self.drag_start_position is not None:
                new_pos = event.globalPosition() - self.drag_start_position
                self.move(new_pos.toPoint())
    def Show_Data_Trabajos(self):
        archivos_para_mostrar = os.listdir(self.variables.ruta_Trabajos_kwe)
        self.ui.Tabla_cola.setRowCount(len(archivos_para_mostrar))
        self.ui.Tabla_cola.setColumnCount(1)
        self.ui.Tabla_cola.setHorizontalHeaderLabels(["Nombre del archivo"])
        self.ui.Tabla_cola.setStyleSheet("color:#000000;")
        for fila, archivo in enumerate(archivos_para_mostrar):
            elemento = QTableWidgetItem(archivo)
            elemento.setFlags(QtCore.Qt.ItemFlag.ItemIsSelectable | QtCore.Qt.ItemFlag.ItemIsEnabled)  # Bloqueamos la edición
            elemento.setForeground(QBrush(QColor(0, 0, 0)))
            self.ui.Tabla_cola.setItem(fila, 0, elemento)
        header = self.ui.Tabla_cola.horizontalHeader()
        header.setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch)
        header.setStyleSheet("background-color:#4096d8; color:#FFFFFF;")

        verticalHeader = self.ui.Tabla_cola.verticalHeader()
        verticalHeader.setStyleSheet("background-color:#4096d8; color:#FFFFFF;")

    def Show_Data_Procesado(self):
        archivos_para_mostrar = os.listdir(self.variables.ruta_exitosos_kwe)
        self.ui.Tabla_Procesados.setRowCount(len(archivos_para_mostrar))
        self.ui.Tabla_Procesados.setColumnCount(1)
        self.ui.Tabla_Procesados.setHorizontalHeaderLabels(["Nombre del archivo"])
        self.ui.Tabla_Procesados.setStyleSheet("color:#000000;")
        for fila, archivo in enumerate(archivos_para_mostrar):
            elemento = QTableWidgetItem(archivo)
            elemento.setFlags(QtCore.Qt.ItemFlag.ItemIsSelectable | QtCore.Qt.ItemFlag.ItemIsEnabled)
            elemento.setForeground(QBrush(QColor(0, 0, 0)))
            self.ui.Tabla_Procesados.setItem(fila, 0, elemento)
        header = self.ui.Tabla_Procesados.horizontalHeader()
        header.setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch)
        header.setStyleSheet("background-color:#4096d8; color:#FFFFFF;")
        verticalHeader = self.ui.Tabla_Procesados.verticalHeader()
        verticalHeader.setStyleSheet("background-color: #4096d8; color:#FFFFFF;")

    def Creacion_Carpetas(self):
        rutas_a_verificar = [
            self.variables.ruta_Trabajos_kwe,
            self.variables.ruta_original_kwe,
            self.variables.ruta_errores_kwe,
            self.variables.ruta_exitosos_kwe,
        ]
        
        todas_existen = all(os.path.exists(ruta) for ruta in rutas_a_verificar)
        
        if todas_existen:
            pass
        else:
            for ruta in rutas_a_verificar:
                if not os.path.exists(ruta):
                    os.makedirs(ruta, exist_ok=True)
            
    def Cerrar(self, clicked=False):
        self.close()
    def Minimizar(self, clicked=False):
        self.showMinimized()
    def Cargar(self, clicked=False):
        self.Creacion_Carpetas()
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
        ubicacion_carga = os.chdir(self.variables.root_directory_system)
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        options |= QFileDialog.Option.HideNameFilterDetails
        options |= QFileDialog.Option.DontResolveSymlinks

        selected_filter = "Hojas de Excel (*.xlsx);;Todos los archivos (*)"
        
        if os.path.isdir(self.variables.ruta_Trabajos_kwe) == True:
            try:
                file_names, filter_selected = QFileDialog.getOpenFileNames(
                    self,
                    "Selecciona archivo(s)",
                    "",
                    selected_filter,
                    options=options
                )
                for nombre_archivo in file_names:
                    shutil.move(nombre_archivo, self.variables.ruta_Trabajos_kwe)
            except:
                pass
        else:
            os.makedirs(self.variables.ruta_Trabajos_kwe)
            try:
                file_names, filter_selected = QFileDialog.getOpenFileNames(
                    self,
                    "Selecciona archivo(s)",
                    "",
                    selected_filter,
                    options=options
                )
                for nombre_archivo in file_names:
                    shutil.move(nombre_archivo, self.variables.ruta_Trabajos_kwe)
            except:
                pass
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    def ComenzarProceso(self, clicked=False):
        if self.Hilo.isRunning():
            self.Hilo.requestInterruption()
        else:
            self.Hilo.start()

    def eliminar(self, clicked=False):
        carpeta_contenido_eliminar = os.listdir(self.variables.ruta_exitosos_kwe)
        for archivo in carpeta_contenido_eliminar:
            if (len(carpeta_contenido_eliminar) != 0):
                try:
                    archivo_completo = os.path.join(self.variables.ruta_exitosos_kwe, archivo)
                    os.remove(archivo_completo)
                except:
                    pass
            else:
                pass

    def RemoveProcessed(self, clicked=False):
        self.Creacion_Carpetas()
        ruta_trabajos_procesados = os.listdir(self.variables.ruta_exitosos_kwe)
        if (len(ruta_trabajos_procesados) == 0):
            Mensajes_Alertas(None,None,None,None,botones=[("Aceptar", self.Aceptar_callback)]).Eliminar_vacio
        else:
            Mensajes_Alertas(None,None,None,None,botones=[("Eliminar", self.eliminar)]).Eliminar_lleno
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()


    def Ayuda(self, clicked=False):
        Mensajes_Alertas(
            "Información de Ayuda",
            'Si tienes problemas con la aplicación debido a que no sabes como guardar tus archivos de excel para que puedan ser transformados.\nPuedes ver el manual de usuario dando click en el boton de "Ver"',
            QMessageBox.Icon.Information,
            None,
            botones = [
                ("Aceptar", self.Aceptar_callback),
                ("Ver", self.Ayuda_callback)
            ]
        ).Apartado_Ayuda
        
        

class trabajohilo(QThread):
    signal = pyqtSignal()
    signalDocumentosErroneos = pyqtSignal(str, str)
    signalShowTrabajos = pyqtSignal()
    signalShowProcesados = pyqtSignal()
    signalNombreArchivo =  pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.variables = Variables()

    def run(self):
        kwe = KenworthConnect()
        mensaje_detalle_error = None
        array_errores = []
        diccionario_archivos = {
            "BCC.xlsx" : kwe.BalanzaComprobacionCierre,
            "BCCM.xlsx" : kwe.BalanzaComprobacionMensual,
            "FFC.xlsx" : kwe.FondoFijoCajaCierre,
            "FFCM.xlsx" : kwe.FondoFijoCajaMensual,
            "DGC.xlsx": kwe.DepositosGarantiaCierre,
            "DGCM.xlsx": kwe.DepositosGarantiaMensual,
            "APC.xlsx": kwe.AnticipoProveedorCierre,
            "APCM.xlsx": kwe.AnticipoProveedorMensual,
            "CCC.xlsx" : kwe.CarteraClientesCierre,
            "CCCM.xlsx" : kwe.CarteraClientesMensual,
            "BES.xlsx" : kwe.balanza_saldos_kweste1004,
            "BVSCP.xlsx" : kwe.balanza_saldos_kweste2001,
            "CES.xlsx" : kwe.cartera_saldos_kweste1004,
            "CVSBP.xlsx" : kwe.cartera_saldos_kweste2001,
            "BESM.xlsx" : kwe.balanza_saldos_kweste_mes1004,
            "BVSCPM.xlsx" : kwe.balanza_saldos_kweste_mes2001,
            "CESM.xlsx" : kwe.cartera_saldos_kweste_mes1004,
            "CVSBPM.xlsx" : kwe.cartera_saldos_kweste_mes2001,
            "FPC.xlsx" : kwe.FacturaProveedorContabilidad,
            "CYFC.xlsx" : kwe.CYFcierre_mensual,
            "CYFCM.xlsx" : kwe.CYFinter_mensual,
            "BCCC.xlsx" : kwe.BalanzaCompletaCierre,
            "BCCCM.xlsx" : kwe.BalanzaCompletaMensual,
            "AMCS.xlsx" : kwe.AnexoMovimientoComparativoServicio,
            "AMCSM.xlsx" : kwe.AnexoMovimientoComparativoServicioMensual,
            "SMK.xlsx" : kwe.ServicioMensualKenmex,
            "SMKM.xlsx" : kwe.ServicioMensualKenmexMensual,
            "CIR.xlsx": kwe.Ventas,
            "IUC.xlsx": kwe.InventarioUnidadesContabilidadCierre,
            "IUCM.xlsx" : kwe.InventarioUnidadesContabilidadMensual,
            "ICC.xlsx" : kwe.InventarioCosteadoContabilidadCierre,
            "ICCM.xlsx" : kwe.InventarioCosteadoContabilidadMenusal,
            "OSC.xlsx": kwe.OrdenesDeServicioContabilidad,
            "VSCM.xlsx": kwe.VentaDeServicioContabilidadMensual,
            "VSC.xlsx": kwe.VentaDeServicioContabilidadCierre,
            "CFDIS.xls": kwe.CFDIsContabilidadCierre,
            "CFDISM.xls": kwe.CFDIsContabilidadMensual,
            "CDEFS.xlsx" : kwe.ComprasDetalladoFactSitic,
            "NCPDFS.xlsx" : kwe.NotasCargoProveedor,
            "NCRFS.xlsx" : kwe.NcrFactSitic,
            "FFS.xlsx" : kwe.FacturasFactSat,
            "NCFS.xlsx" : kwe.NotaCreditoFactSat,
        }
        while True:
            carpeta_de_trabajos = os.listdir(self.variables.ruta_Trabajos_kwe)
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
                            Metodo(nombre_archivo = nombre_archivo, df=None)
                            self.Comprobacion_Originales(nombre_archivo)
                            self.signalShowTrabajos.emit()
                            self.signalShowProcesados.emit()
                        except Exception as e:
                            array_errores.append(nombre_archivo)
                            mensaje_detalle_error = traceback.format_exc()
                            self.Comprobacion_Errores(nombre_archivo)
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
                if mensaje_detalle_error is not None:
                    self.signalDocumentosErroneos.emit(mensaje, mensaje_detalle_error)
                else:
                    self.signalDocumentosErroneos.emit(mensaje, None)
                continue
            self.signalShowTrabajos.emit()
            self.signalShowProcesados.emit()

    def Comprobacion_Originales(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_original_kwe, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_original_kwe)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_original_kwe)
    def Comprobacion_Errores(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_errores_kwe, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_errores_kwe)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_errores_kwe)
