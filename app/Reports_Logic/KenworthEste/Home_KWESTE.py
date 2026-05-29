# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import sys
import os
import shutil
from ..globalModulesShare.resources import *
from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import *
from PyQt6.QtGui import QIcon, QPixmap, QBrush, QColor
from PyQt6.QtCore import Qt, QThread, pyqtSignal
import concurrent.futures
from webbrowser import *
from ..globalModulesShare.ContenedorVariables import Variables
from ..globalModulesShare.Inicio_FechaMovimiento import *
from .Controller.FiltrosReportesAutonomosController import FiltrosReportesAutonomosController
from .Controller.ProgramacionTiemposEjecucion import ProgramacionTiemposEjecucion
from ..globalModulesShare.BuclePeriodicidad import BuclePeriodicidadController
from ..globalModulesShare.ContactosAlertasController import ContactosAlertasController, EnvioAlertaController
from .KenworthConnect import *
from ..globalModulesShare.InicialClassObjetivos import *
from ..ventanaspy.V_KWESTE import *
from ..globalModulesShare.Home_rutas import *
from ..globalModulesShare.ConexionDB import *
from .Controller.Vendedores import *
from .Controller.VendedoresVentasPerdidas import VendedoresVentasPerdidaController
from ..globalModulesShare.mensajes_alertas import Mensajes_Alertas
import subprocess
import traceback

class Home_KWESTE(QMainWindow, QDialog):
    closed = pyqtSignal()
    def __init__(self):
        super(Home_KWESTE,self).__init__()
        self.variables = Variables()
        Icon_Cerrar = QIcon(":/Source/Icon_Close.png")
        Icon_Minimizar = QIcon(":/Source/Icon_Minimize.png")
        Icon_Help = QIcon(":/Source/Icon_Help.png")
        Icon_Delete = QIcon(":/Source/Icon_Delete.png")
        Icon_Proccess = QIcon(":/Source/Icon_Proccess.png")
        Icon_Upload = QIcon(":/Source/Icon_Upload.png")
        logo_KWESTE = QPixmap(":/Source/l_vertical.png")
        self.setWindowIcon(QIcon(":/Source/LOGO_KREI_3.ico"))
        
        self.Creacion_Carpetas()
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.ventKWESTE = Ui_Kenworth_del_Este()
        self.ventKWESTE.setupUi(self)
        self.ventKWESTE.lblLogoKWESTE.setPixmap(logo_KWESTE)
        self.ventKWESTE.btc_btc_Cerrar.setIcon(Icon_Cerrar)
        self.ventKWESTE.btc_btc_Minimizar.setIcon(Icon_Minimizar)
        self.ventKWESTE.btn_btn_Ayuda.setIcon(Icon_Help)
        self.ventKWESTE.btn_btn_Eliminar.setIcon(Icon_Delete)
        self.ventKWESTE.btn_btn_Eliminar.setIconSize(QtCore.QSize(24, 24))
        self.ventKWESTE.btn_btn_Comenzar.setIcon(Icon_Proccess)
        self.ventKWESTE.btn_btn_Comenzar.setIconSize(QtCore.QSize(24, 24))
        self.ventKWESTE.btn_btn_Subir.setIcon(Icon_Upload)
        self.ventKWESTE.btn_btn_Subir.setIconSize(QtCore.QSize(24, 24))
        self.Hilo = trabajohilo()
        self.hiloAutomaticoDB = EjecucionAutomaticaDBThread()
        self.ventKWESTE.btn_btn_Subir.clicked.connect(self.Cargar)
        self.ventKWESTE.btn_btn_Comenzar.clicked.connect(self.ComenzarProceso)
        self.ventKWESTE.btn_btn_Eliminar.clicked.connect(self.RemoveProcessed)
        self.ventKWESTE.btn_btn_Ayuda.clicked.connect(self.Ayuda)
        self.ventKWESTE.btc_btc_Cerrar.clicked.connect(self.Cerrar)
        self.ventKWESTE.btc_btc_Minimizar.clicked.connect(self.Minimizar)
        self.ventKWESTE.btn_btn_Errores.clicked.connect(self.abrir_ruta_errores)
        self.ventKWESTE.btn_btn_Originales.clicked.connect(self.abrir_ruta_originales)
        self.ventKWESTE.btn_btn_Procesados.clicked.connect(self.abrir_ruta_procesados)

        self.ventKWESTE.actionObjetivos_Mensuales_PagosClientes.triggered.connect(self.ObjetivosPagoClientes)
        self.ventKWESTE.actionFechaMovimiento.triggered.connect(self.FechaMovimiento)
        self.ventKWESTE.actionDirecciones_de_envio.triggered.connect(self.direcciones_envio)
        self.ventKWESTE.actionDepartamentos.triggered.connect(self.departamentos_vendedores)
        self.ventKWESTE.actionVendedoresVentasPerdidas.triggered.connect(self.ventanaVentasPerdidas)
        self.ventKWESTE.actionBadeDeDatos.triggered.connect(self.conexionBaseDatos)
        self.ventKWESTE.actionContactoAlertas.triggered.connect(self.contactosAlertas)
        
        self.ventKWESTE.actionFiltros.triggered.connect(self.FechaInicialAndFinal)
        self.ventKWESTE.actionProgramacinDeTiempos.triggered.connect(self.abrir_programacion_tiempos)

        self.Hilo.signal.connect(self.mensajeTrabajoTerminado)
        self.Hilo.signalDocumentosErroneos.connect(self.mensajeArchivoErroneo)
        self.Hilo.signalNombreArchivo.connect(self.nombreArchivoTrabajando)
        self.Hilo.signalShowTrabajos.connect(self.Show_Data_Trabajos)
        self.Hilo.signalShowProcesados.connect(self.Show_Data_Procesado)

        # self.hiloAutomaticoDB.signal.connect(self.mensajeTrabajoTerminado)
        self.hiloAutomaticoDB.signalDocumentosErroneos.connect(self.mensajeArchivoErroneo)
        self.hiloAutomaticoDB.signalNombreArchivo.connect(self.nombreArchivoTrabajando)
        self.hiloAutomaticoDB.signalShowTrabajos.connect(self.Show_Data_Trabajos)
        self.hiloAutomaticoDB.signalShowProcesados.connect(self.Show_Data_Procesado)

        self.variables.actualizar_fecha_movimiento()
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    
    def closeEvent(self, event):
        super().closeEvent(event)
        self.closed.emit()

    def Aceptar_callback(self, clic=False):
        pass
    
    def Ayuda_callback(self, clic=False):
        open_new(self.variables.pdf_BI)

    def conexionBaseDatos(self):
        self.ventana_conexion = ConexionDB()
        self.ventana_conexion.show()
        
    def ventanaVentasPerdidas(self):
        self.ventasPerdidasVentana = VendedoresVentasPerdidaController()
        self.ventasPerdidasVentana.show()

    def departamentos_vendedores(self):
        self.ventana_departamentos = Vendedores()
        self.ventana_departamentos.show()

    def direcciones_envio(self):
        self.ventana_rutas = rutas()
        self.ventana_rutas.show()

    def ObjetivosPagoClientes(self):
        self.ventana_obj = ClassPrincipalObjPagos()
        self.ventana_obj.show()

    def FechaMovimiento(self):
        self.ventana_obj = Home_DateMovement()
        self.ventana_obj.show()
        
# OPCIONES GLOBALES
    def FechaInicialAndFinal(self):
        self.ventanaFiltros = FiltrosReportesAutonomosController()
        self.ventanaFiltros.show()
    
    def abrir_programacion_tiempos(self):
        self.ventanaProgramacion = ProgramacionTiemposEjecucion()
        self.ventanaProgramacion.show()

    def contactosAlertas(self):
        self.ventanaContactosAlertas = ContactosAlertasController()
        self.ventanaContactosAlertas.show()

    def abrir_ruta_errores(self):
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
    
    def abrir_ruta_originales(self):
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
    
    def abrir_ruta_procesados(self):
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
            self.ventKWESTE.lbl_TrabajandoCon.setText(f'Trabajando Con:')
            self.ventKWESTE.lbl_NombreReporte.setText(f'{nombre}')
        else:
            self.ventKWESTE.lbl_TrabajandoCon.setText(f'TERMINADO')
            self.ventKWESTE.lbl_NombreReporte.setText(f'')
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
        self.ventKWESTE.Tabla_cola.setRowCount(len(archivos_para_mostrar))
        self.ventKWESTE.Tabla_cola.setColumnCount(1)
        self.ventKWESTE.Tabla_cola.setHorizontalHeaderLabels(["Nombre del archivo"])
        self.ventKWESTE.Tabla_cola.setStyleSheet("color:#000000;")
        for fila, archivo in enumerate(archivos_para_mostrar):
            elemento = QTableWidgetItem(archivo)
            elemento.setFlags(QtCore.Qt.ItemFlag.ItemIsSelectable | QtCore.Qt.ItemFlag.ItemIsEnabled)
            elemento.setForeground(QBrush(QColor(0, 0, 0)))
            self.ventKWESTE.Tabla_cola.setItem(fila, 0, elemento)
        header = self.ventKWESTE.Tabla_cola.horizontalHeader()
        header.setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch)
        header.setStyleSheet("background-color:#4096d8; color:#FFFFFF;")

        verticalHeader = self.ventKWESTE.Tabla_cola.verticalHeader()
        verticalHeader.setStyleSheet("background-color:#4096d8; color:#FFFFFF;")

    def Show_Data_Procesado(self):
        archivos_para_mostrar = os.listdir(self.variables.ruta_exitosos_kwe)
        self.ventKWESTE.Tabla_Procesados.setRowCount(len(archivos_para_mostrar))
        self.ventKWESTE.Tabla_Procesados.setColumnCount(1)
        self.ventKWESTE.Tabla_Procesados.setHorizontalHeaderLabels(["Nombre del archivo"])
        self.ventKWESTE.Tabla_Procesados.setStyleSheet("color:#000000;")
        for fila, archivo in enumerate(archivos_para_mostrar):
            elemento = QTableWidgetItem(archivo)
            elemento.setFlags(QtCore.Qt.ItemFlag.ItemIsSelectable | QtCore.Qt.ItemFlag.ItemIsEnabled)
            elemento.setForeground(QBrush(QColor(0, 0, 0)))
            self.ventKWESTE.Tabla_Procesados.setItem(fila, 0, elemento)
        header = self.ventKWESTE.Tabla_Procesados.horizontalHeader()
        header.setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch)
        header.setStyleSheet("background-color:#4096d8; color:#FFFFFF;")
        verticalHeader = self.ventKWESTE.Tabla_Procesados.verticalHeader()
        verticalHeader.setStyleSheet("background-color: #4096d8; color:#FFFFFF;")

    def Creacion_Carpetas(self):
        rutas_a_verificar = [
            self.variables.ruta_Trabajos_kwe,
            self.variables.ruta_original_kwe,
            self.variables.ruta_errores_kwe,
            self.variables.ruta_exitosos_kwe
        ]
        
        todas_existen = all(os.path.exists(ruta) for ruta in rutas_a_verificar)
        
        if todas_existen:
            pass
        else:
            for ruta in rutas_a_verificar:
                if not os.path.exists(ruta):
                    os.makedirs(ruta, exist_ok=True)
            
    def Cerrar(self):
        self.close()
    
    def Minimizar(self):
        self.showMinimized()
    
    def Cargar(self):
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

    def ComenzarProceso(self):
        if self.ventKWESTE.casilla_ejecucionAutomaticaDB.isChecked():
            controlador_bucle = BuclePeriodicidadController(
                concesionario = "Kenworth DAF del Este",
                rutaArchivo = Variables().help_directory,
                nombreArchivo = Variables().nombreDocumentoTiemposEjecucion
            )
            
            concesionario_existe = controlador_bucle.comprobarDocumentoTiempos()
            
            if concesionario_existe:
                print("Concesionario validado con éxito. Preparando el hilo...")
                
                # Le pasamos el controlador que contiene los tiempos al Hilo
                self.hiloAutomaticoDB.set_controlador(controlador_bucle)
                
                # Arrancamos el hilo, gatillando el método `run()` de EjecucionAutomaticaDBThread
                self.hiloAutomaticoDB.start()
            else:
                print("No se pudo iniciar el proceso: El documento no existe o el concesionario no está en el JSON.")

        if self.Hilo.isRunning():
            self.Hilo.requestInterruption()
        else:
            self.Hilo.start()

    def eliminar(self):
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

    def RemoveProcessed(self):
        self.Creacion_Carpetas()
        ruta_trabajos_procesados = os.listdir(self.variables.ruta_exitosos_kwe)
        if (len(ruta_trabajos_procesados) == 0):
            Mensajes_Alertas(None,None,None,None,botones=[("Aceptar", self.Aceptar_callback)]).Eliminar_vacio
        else:
            Mensajes_Alertas(None,None,None,None,botones=[("Eliminar", self.eliminar)]).Eliminar_lleno
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def Ayuda(self):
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
        array_errores = []
        detalle_error = None
        kwe = KenworthConnect()
        diccionario_archivos = {
            "CE.xlsx" : kwe.Credito,
            "ICE.xlsx" : kwe.Inventario,
            "BOE.xlsx" : kwe.BackOrders,
            "SVE.xlsx" : kwe.SalidasEnVale,
            "SCE.xlsx" : kwe.SeguimientoCores,
            "OSE.xlsx" : kwe.OrdenesDeServicio,
            "TEE.xlsx" : kwe.TrabajosPorEstado,
            "PCE.xlsx" : kwe.PagoClientes,
            "CDE.xlsx" : kwe.Compras,
            "IUE.xlsx" : kwe.InventarioUnidades,
            "SDE.xlsx" : kwe.ServicioDetallado,
            "SDET.xlsx": kwe.ServicioDetalladoTecnicos,
            "TTF.xlsx" : kwe.TrabajosPorTecnicosFact,
            "RE.xlsx" : kwe.Refacciones,
            "RFE.xlsx" : kwe.ResultadosFinancieros,
            "VPMATRIZ.xls" : kwe.VentasPerdidasMatriz,
            "VPTREBOL.xls" : kwe.VentasPerdidasTrebol,
            "VPVERACRUZ.xls" : kwe.VentasPerdidasVeracruz,
            "VPORIZABA.xls" : kwe.VentasPerdidasOrizaba,
            "VPTEHUACAN.xls" : kwe.VentasPerdidasTehuacan,
            "VPVILLAHERMOSA.xls" : kwe.VentasPerdidasVillahermosa,
            "VPCOATZACOALCOS.xls" : kwe.VentasPerdidasCoatzacoalcos,
            "VPMERIDA.xls" : kwe.VentasPerdidasMerida,
            "VPTUXTLA1.xls" : kwe.VentasPerdidasTuxtla1,
            "VPOAXACA.xls" : kwe.VentasPerdidasOaxaca,
            "VPTUXTLA2.xls" : kwe.VentasPerdidasTuxtla2,
            "NCP.xlsx":kwe.NotaCreditoProveedor,
            "RIE.xlsx":kwe.ReporteInventarioConnect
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
                            Metodo(nombre_archivo=nombre_archivo, df=None)
                            self.Comprobacion_Originales(nombre_archivo)
                            self.signalShowTrabajos.emit()
                            self.signalShowProcesados.emit()
                        except Exception as e:
                            array_errores.append(nombre_archivo)
                            detalle_error = traceback.format_exc()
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
                if detalle_error is not None:
                    self.signalDocumentosErroneos.emit(mensaje, detalle_error)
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

class EjecucionAutomaticaDBThread(QThread):
    signal = pyqtSignal()
    signalDocumentosErroneos = pyqtSignal(str, str)
    signalShowTrabajos = pyqtSignal()
    signalShowProcesados = pyqtSignal()
    signalNombreArchivo = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.reportesProcesados = []
        self.variables = Variables()
        self.conn = None
        self.cursor = None
        self.rutaDocumentoFiltros = Variables().help_directory
        self.nombreDocumentoFiltros = Variables().nombre_archivo_configuracion_filtros_reportes_autonomos
        self.datasets = {}
        self.controlador = None
        
    def set_controlador(self, controlador_bucle):
        """Recibe la instancia configurada del controlador"""
        self.controlador = controlador_bucle

    def comprobarDocumentoFiltros(self):
        documento = creacion_json(self.rutaDocumentoFiltros, self.nombreDocumentoFiltros, None).comprobar_existencia
        if documento and isinstance(documento, list) and len(documento) > 0:
            return documento, True
        return None, False
        
    def set_connection(self, conn, cursor):
        self.conn = conn
        self.cursor = cursor
        if self.conn is not None and self.cursor is not None:
            print("Conexión recibida correctamente en el hilo de EjecucionAutomaticaDB")
        else:
            print("No se recibió una conexión válida en el hilo de EjecucionAutomaticaDB")

    def ejecutar_procesamiento_reportes(self):
        """
        Toda tu lógica pesada de negocio original se ejecuta aquí.
        Esta función será invocada por el Bucle de periodicidad cada vez que se cumpla el tiempo.
        """
        print("-> [HILO] Iniciando descarga y procesamiento de reportes programados...")
        
        # Reseteamos estados de la ejecución anterior para evitar acumulación
        self.reportesProcesados = []
        self.datasets = {}
        
        lista_documentos, estado = self.comprobarDocumentoFiltros()
        kwe = KenworthConnect()
        if not estado:
            print("Archivo de configuración de filtros vacío o no encontrado.")
            # Opcional: Enviar alerta de que no se encontró la configuración
            alerta = EnvioAlertaController(mensaje="⚠️ Alerta de Sistema: Archivo de configuración de filtros vacío o no encontrado.")
            alerta.enviar_alerta_correo()
            alerta.enviar_alerta_whatsapp_simple()
            return
        
        # 1. Estructura Base: Guardamos las plantillas de Query
        estructuraBaseReportes = {
            'FacturaVentasRefacciones': {
                'nombre_archivo': 'RE.xlsx',
                'nombreReporte': 'FACTURAS DE VENTAS DE REFACCIONES',
                'funcion': kwe.Refacciones,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[ReportesSPVentasDetallado]
                    @TiposDoctos = NULL, @IncluyeCores = 1, @AfectarUtilidad = 0, @Departamentos = '1',
                    @ArticulosCat = NULL, @Articulos = NULL, @SeriesFacturas = NULL, @SeriesNotasCredito = NULL,
                    @Sucursales = NULL, @IdCliente = NULL, @Vendedores = NULL,
                    @FechaDoctoRangoIni = '{fecha_ini_sql}', @FechaDoctoRangoFin = '{fecha_fin_sql}',
                    @FormatoQuery = 1, @RegresarComoQuery = 0, @Unidades = 0, @FormaPago = NULL, @IdMoneda = NULL,
                    @IdArticuloClasTipo = NULL, @IdTipoGrupo = NULL, @SoloCteFlotDep = 0, @ConverteoFiltra = 'C',
                    @IncluirCostosContabilidad = 0, @ConsultaReporteInventario = 1, @Tabla = NULL, @Tabla2 = NULL,
                    @SaleForceService = 0, @SalesI = 0, @IndicadorETL = 0, @IntercambiarCtePxCteS = 0,
                    @IdUsuarioActual = 11604, @IdSucursalActual = 21, @IdsGruposClientes = NULL, @RegresarFiltrosGenerales = 0
                """
            },
            'VentaServicioDetallado': {
                'nombre_archivo': 'SDE.xlsx',
                'nombreReporte': 'VENTA DE SERVICIO DETALLADO',
                'funcion': kwe.ServicioDetallado,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[VentasServicioSA]
                    @IdCliente='',
                    @IdSucursal='',
                    @FechaInicial='{fecha_ini_sql}', ,
                    @FechaFinal='{fecha_fin_sql}',
                    @Cores=0,
                    @VentaInterna=1,
                    @TipoConsulta=1,
                    @Articulo='',
                    @FormaPago=NULL,
                    @IdMoneda=1,
                    @IdArea='',
                    @TipoServicio='',
                    @IncluirNC=1,
                    @TablaTemp='',
                    @MonedaSeleccionada=0,
                    @IncluirMovtosConta=0,
                    @IncluirTrabajoTec=0,
                    @IncluirTrabFact=0,
                    @VIIgualDepto=1,
                    @IdUsuarioActual=NULL,
                    @IdSucursalActual=NULL,
                    @IncluirCitas=0,
                    @VIIgualDeptoDifSuc=0
                """
            },
            'VencimientoClientesCredito': {
                'nombre_archivo': 'CE.xlsx',
                'nombreReporte': 'VENCIMIENTO CLIENTES (CREDITO)',
                'funcion': kwe.Credito,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[ClientesVencimientos]
                    @Clientes = NULL,
                    @Actual = 0,
                    @Fecha = '{fecha_fin_sql}',
                    @IdMoneda = 0,
                    @IdVendedor = NULL,
                    @IdSucursal = NULL,
                    @Cores = NULL,
                    @Col1 = 30,
                    @Col2 = 60,
                    @Col3 = 90,
                    @DiasVencido = 0,
                    @SaldoaFavor = 1,
                    @TipoReporte = 0,
                    @Departamento = '1, 2, 5',
                    @InsertarCIC = 0,
                    @SaldosFavorFContado = 0,
                    @TipoDoctos = '2, 6',
                    @IncluirGrupo = 0,
                    @Grupos = NULL,
                    @IdComprobacion = NULL,
                    @EnviarReporte = 0,
                    @IdSucursalResponsable = NULL,
                    @IncluirRequisContado = 0,
                    @RegresarFiltros = 0,
                    @TablaIndidcadores = 0,
                    @TablConciliacion = NULL,
                    @FormaPago = '',
                    @SoloDF = 0,
                    @SaleForceService = 0
                """
            },
            'VencimientoClientesSalidasVale': {
                'nombre_archivo': 'SVE.xlsx',
                'nombreReporte': 'VENCIMIENTO CLIENTES (SALIDAS EN VALE)',
                'funcion': kwe.SalidasEnVale,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[ClientesVencimientos]
                    @Clientes = NULL,
                    @Actual = 0,
                    @Fecha = '{fecha_fin_sql}',
                    @IdMoneda = 0,
                    @IdVendedor = NULL,
                    @IdSucursal = NULL,
                    @Cores = NULL,
                    @Col1 = 30,
                    @Col2 = 60,
                    @Col3 = 90,
                    @DiasVencido = 0,
                    @SaldoaFavor = 1,
                    @TipoReporte = 0,
                    @Departamento = '1, 2, 5',
                    @InsertarCIC = 0,
                    @SaldosFavorFContado = 0,
                    @TipoDoctos = '8',
                    @IncluirGrupo = 0,
                    @Grupos = NULL,
                    @IdComprobacion = NULL,
                    @EnviarReporte = 0,
                    @IdSucursalResponsable = NULL,
                    @IncluirRequisContado = 0,
                    @RegresarFiltros = 0,
                    @TablaIndidcadores = 0,
                    @TablConciliacion = NULL,
                    @FormaPago = '',
                    @SoloDF = 0,
                    @SaleForceService = 0
                """
            },
            'ReporteComprasDetallado': {
                'nombre_archivo': 'CDE.xlsx',
                'nombreReporte': 'REPORTE DE COMPRAS DETALLADO',
                'funcion': kwe.Compras,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC ReportesSP.ReportesSPComprasDetallado
                    @TiposDoctos='2',
                    @TiposInventarios=null,
                    @IncluyeCores=1,
                    @Departamentos='1',
                    @ArticulosCat=null,
                    @Articulos=null,
                    @Sucursales=null,
                    @Proveedores=null,
                    @TipoFecha='0',
                    @FechaIni='{fecha_ini_sql}',
                    @FechaFin='{fecha_fin_sql}',
                    @Moneda=1,
                    @NotasCargo=0,
                    @MonedaSeleccionada=0,
                    @SaleForceService=0
                """
            },
            'Unidades': {
                'nombre_archivo': 'IUE.xlsx',
                'nombreReporte': 'INVENTARIO DE UNIDADES',
                'funcion': kwe.InventarioUnidades,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[ReporteUnidades]
                    @TipoUnidad='1',
                    @EstadoUnidad='',
                    @TipoInventario='2,27',
                    @Modelo='',
                    @Condicion='1,2',
                    @Costos=0, 
                    @ParaInv=1,
                    @IdVendedores=null,
                    @Deptos='3, 4, 27',
                    @EsNotificacion=0,
                    @EsRevaluacion=0,
                    @FechaRevaluacion=null,
                    @RegresaQuery=Null,
                    @IdUsuarioActual=null,
                    @IdSucursalActual=null,
                    @IncluirVentas=1,
                    @FechaDoctoRangoIni='{fecha_ini_sql}',
                    @FechaDoctoRangoFin='{fecha_fin_sql}',
                    @IdMoneda=1,
                    @Sucursales=null,
                    @EsIndicadores=0
                """
            },
        }

        # 2. Match de fechas dinámico contra el JSON de filtros
        diccionarioProcedimientosDB = {}
        for llave, info in estructuraBaseReportes.items():
            config_json = next((item for item in lista_documentos if item.get("nombreReporte", "").upper() == info['nombreReporte'].upper()), None)
            
            if config_json and config_json.get("fechaInicial") and config_json.get("fechaFinal"):
                di, mi, ai = config_json["fechaInicial"].split("-")
                df, mf, af = config_json["fechaFinal"].split("-")
                
                query_listo = info['query_template'].format(
                    fecha_ini_sql=f"{ai}-{mi}-{di}", 
                    fecha_fin_sql=f"{af}-{mf}-{df}"
                )
                
                diccionarioProcedimientosDB[llave] = {
                    'nombre_archivo': info['nombre_archivo'],
                    'nombreReporte': info['nombreReporte'],
                    'query': query_listo,
                    'funcion': info['funcion']
                }

        if not diccionarioProcedimientosDB:
            print("No se encontraron reportes emparejados con filtros válidos.")
            alerta = EnvioAlertaController(mensaje="⚠️ No se encontraron reportes emparejados con filtros válidos en el archivo de configuración.")
            alerta.enviar_alerta_correo()
            alerta.enviar_alerta_whatsapp_simple()
            return

        errores, detalle_errores = [], []
        
        # 3. Función de procesamiento por hilo autónomo en el Pool
        def ejecutar_procedimiento(nombreProc, info):
            nombre_archivo = info['nombre_archivo']
            nombre_reporte_legible = info['nombreReporte']
            queryProc = info['query']
            funcion = info['funcion']
            try:
                self.signalNombreArchivo.emit(nombre_archivo)
                
                # Intentar conexión a Base de Datos
                try:
                    conn, cursor = ConexionDB().conectarDB()
                    if conn is None: 
                        raise Exception("Error de conexión: El método conectarDB() devolvió None.")
                except Exception as db_err:
                    raise Exception(f"Falla crítica de Conexión a Base de Datos -> {str(db_err)}")
                
                # Intentar lectura de Query
                try:
                    df = pd.read_sql(queryProc, conn)
                    conn.commit()
                except Exception as sql_err:
                    raise Exception(f"Falla al ejecutar Query SQL -> {str(sql_err)}")
                
                # Intentar desarrollo/procesamiento del reporte (Función interna)
                try:
                    funcion(nombre_archivo, df)
                    self.Comprobacion_Originales(nombre_archivo)
                except Exception as func_err:
                    raise Exception(f"Falla en el desarrollo/guardado del reporte -> {str(func_err)}")
                
                return nombreProc, nombre_reporte_legible, df, None
                
            except Exception as e:
                self.Comprobacion_Errores(nombre_archivo)
                return nombreProc, nombre_reporte_legible, None, str(e)
            finally:
                self.signalShowTrabajos.emit()
                self.signalShowProcesados.emit()
                if 'cursor' in locals() and cursor:
                    try: cursor.close()
                    except: pass
                if 'conn' in locals() and conn:
                    try: conn.close()
                    except: pass

        # 4. Pool multi-hilos ejecutor
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
            futuros = {executor.submit(ejecutar_procedimiento, k, v): k for k, v in diccionarioProcedimientosDB.items()}
            for futuro in concurrent.futures.as_completed(futuros):
                nombreProc, nombre_reporte_legible, df, error = futuro.result()
                if error:
                    errores.append(nombre_reporte_legible)
                    detalle_errores.append(f"❌ {nombre_reporte_legible}: {error}")
                else:
                    self.datasets[nombreProc] = df
                    self.reportesProcesados.append(nombre_reporte_legible)
        
        # =========================================================================
        # 5. CONSTRUCCIÓN DEL REPORTE DETALLADO PARA EL CUERPO DEL CORREO
        # =========================================================================
        lineas_mensaje = []
        lineas_mensaje.append("RESUMEN DE EJECUCIÓN AUTÓNOMA DE REPORTES\n")
        
        lineas_mensaje.append("✅ REPORTES PROCESADOS CON ÉXITO:")
        if self.reportesProcesados:
            for rep in self.reportesProcesados:
                lineas_mensaje.append(f"  • {rep}")
        else:
            lineas_mensaje.append("  • Ninguno")
            
        lineas_mensaje.append("\n❌ REPORTES CON ERRORES / NO PROCESADOS:")
        if detalle_errores:
            for detr in detalle_errores:
                lineas_mensaje.append(f"  • {detr}")
        else:
            lineas_mensaje.append("  • Ninguno (¡Todo se procesó correctamente!)")
            
        # Unimos todo el arreglo en una sola cadena de texto separada por saltos de línea
        mensaje_completo_correo = "\n".join(lineas_mensaje)
        
        # Consola de debug
        print("\n" + "="*50)
        print(mensaje_completo_correo)
        print("="*50 + "\n")
        
        # Enviar la alerta unificada por correo
        alerta = EnvioAlertaController(mensaje=mensaje_completo_correo)
        alerta.enviar_alerta_correo()
        alerta.enviar_alerta_whatsapp_simple()
        
        self.signalNombreArchivo.emit("")
        
        if errores:
            mensaje_interfaz = "".join(f"{x}.- {i}\n" for x, i in enumerate(errores, 1))
            self.signalDocumentosErroneos.emit(mensaje_interfaz, "\n".join(detalle_errores))
        else:
            pass
            # self.signal.emit()
    def run(self):
        """
        Al heredar de QThread, el método run() dicta qué se ejecuta en segundo plano.
        Aquí iniciamos el bucle del controlador pasándole una referencia de este hilo.
        """
        print("Iniciando infraestructura de ejecución automática en segundo plano...")
        if self.controlador:
            # Le inyectamos una referencia de este hilo al controlador para que pueda mandar a llamar
            # la función 'ejecutar_procesamiento_reportes' cada vez que expire el temporizador.
            self.controlador.hilo_trabajador = self
            self.controlador.iniciar_bucle_periodicidad()
        else:
            print("Error fatal: El hilo inició sin un controlador de tiempos asignado.")

    def Comprobacion_Originales(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_original_kwe, file_name)
        if os.path.exists(ruta_origen):
            if os.path.exists(destino_archivoOriginal): os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_original_kwe)

    def Comprobacion_Errores(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_errores_kwe, file_name)
        if os.path.exists(ruta_origen):
            if os.path.exists(destino_archivoOriginal): os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_errores_kwe)