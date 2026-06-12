# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import sys
import os
import shutil
import subprocess
from webbrowser import *

from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import *
from PyQt6.QtGui import QIcon, QPixmap, QBrush, QColor
from PyQt6.QtCore import Qt, pyqtSignal, QPointF

# Importación de controladores y dependencias compartidas
from ..globalModulesShare.resources import *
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

from .Hilos_KWESTE import Hilos_KWESTE, EjecucionAutomaticaDBThread


class Home_KWESTE(QMainWindow, QDialog):
    closed = pyqtSignal()
    
    def __init__(self):
        super(Home_KWESTE, self).__init__()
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
        
        # INSTANCIA DE LA NUEVA CLASE SEPARADA
        self.Hilo = Hilos_KWESTE()
        self.hiloAutomaticoDB = EjecucionAutomaticaDBThread()
        
        # Conexiones de Eventos de la Interfaz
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

        # Enlace de señales compartidas del nuevo hilo asíncrono
        self.Hilo.signal.connect(self.mensajeTrabajoTerminado)
        self.Hilo.signalDocumentosErroneos.connect(self.mensajeArchivoErroneo)
        self.Hilo.signalNombreArchivo.connect(self.nombreArchivoTrabajando)
        self.Hilo.signalShowTrabajos.connect(self.Show_Data_Trabajos)
        self.Hilo.signalShowProcesados.connect(self.Show_Data_Procesado)

        # Enlace de señales para la base de datos automática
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

    def Aceptar_callback(self, checked=False):
        pass
    
    def Ayuda_callback(self, checked=False):
        open_new(self.variables.pdf_BI)

    def conexionBaseDatos(self, checked=False):
        self.ventana_conexion = ConexionDB()
        self.ventana_conexion.show()
        
    def ventanaVentasPerdidas(self, checked=False):
        self.ventasPerdidasVentana = VendedoresVentasPerdidaController()
        self.ventasPerdidasVentana.show()

    def departamentos_vendedores(self, checked=False):
        self.ventana_departamentos = Vendedores()
        self.ventana_departamentos.show()

    def direcciones_envio(self, checked=False):
        self.ventana_rutas = rutas()
        self.ventana_rutas.show()

    def ObjetivosPagoClientes(self, checked=False):
        self.ventana_obj = ClassPrincipalObjPagos()
        self.ventana_obj.show()

    def FechaMovimiento(self, checked=False):
        self.ventana_obj = Home_DateMovement()
        self.ventana_obj.show()
        
    def FechaInicialAndFinal(self, checked=False):
        self.ventanaFiltros = FiltrosReportesAutonomosController()
        self.ventanaFiltros.show()
    
    def abrir_programacion_tiempos(self, checked=False):
        self.ventanaProgramacion = ProgramacionTiemposEjecucion()
        self.ventanaProgramacion.show()

    def contactosAlertas(self, checked=False):
        self.ventanaContactosAlertas = ContactosAlertasController()
        self.ventanaContactosAlertas.show()

    def abrir_ruta_errores(self, checked=False):
        self.Creacion_Carpetas()
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        file_path, _ = QFileDialog.getOpenFileNames(self, 'Abrir Archivo Excel', self.variables.ruta_errores_kwe, 'Excel Archivos (*.xlsx);; CSV Archivos (*.csv)', options=options)
        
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
                    botones=[("Aceptar", self.Aceptar_callback)]
                ).mostrar
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    
    def abrir_ruta_originales(self, checked=False):
        self.Creacion_Carpetas()
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        file_path, _ = QFileDialog.getOpenFileNames(self, 'Abrir Archivo Excel', self.variables.ruta_original_kwe, 'Excel Archivos (*.xlsx);; CSV Archivos (*.csv)', options=options)
        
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
                    botones=[("Aceptar", self.Aceptar_callback)]
                ).mostrar
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    
    def abrir_ruta_procesados(self, checked=False):
        self.Creacion_Carpetas()
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        file_path, _ = QFileDialog.getOpenFileNames(self, 'Abrir Archivo Excel', self.variables.ruta_exitosos_kwe, 'Excel Archivos (*.xlsx);; CSV Archivos (*.csv)', options=options)
        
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
                    botones=[("Aceptar", self.Aceptar_callback)]
                ).mostrar
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    
    def mensajeTrabajoTerminado(self):
        Mensajes_Alertas(
            "Trabajos Terminados",
            "Todos los trabajos que se comenzaron fueron insertados por el proceso lógico del sistema.",
            QMessageBox.Icon.Information,
            None,
            botones=[("Aceptar", self.Aceptar_callback)]
        ).mostrar
        self.nombreArchivoTrabajando("")
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def mensajeArchivoErroneo(self, mensaje, detalle=None):
        explicacion_defecto = "Cuando el sistema muestra un error como este, existen algunos factores que se tienen que tomar en cuenta:\n1.- El nombre del documento no tiene la nomenclatura correcta.\n2.- El documento original no contiene las columnas a trabajar o su contendo es incorrecto.\n3.- EL documento no es el correcto o esta corrupto."
        if detalle is not None:
            explicacion_defecto += f"\nDetalles del error:\n{detalle}"

        Mensajes_Alertas(
            "Errores durante el proceso",
            f'Los documentos que no se lograron procesar son:\n{mensaje}\nLa ruta de los errores es:\n {self.variables.ruta_errores_kwe}',
            QMessageBox.Icon.Critical,
            explicacion_defecto,
            botones=[("Aceptar", self.Aceptar_callback)]
        ).mostrar
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def nombreArchivoTrabajando(self, nombre):
        if nombre != "":
            self.ventKWESTE.lbl_TrabajandoCon.setText('Trabajando Con:')
            self.ventKWESTE.lbl_NombreReporte.setText(f'{nombre}')
        else:
            self.ventKWESTE.lbl_TrabajandoCon.setText('TERMINADO')
            self.ventKWESTE.lbl_NombreReporte.setText('')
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

    def Show_Data_Trabajos(self, checked=False):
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
        self.ventKWESTE.Tabla_cola.verticalHeader().setStyleSheet("background-color:#4096d8; color:#FFFFFF;")

    def Show_Data_Procesado(self, checked=False):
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
        self.ventKWESTE.Tabla_Procesados.verticalHeader().setStyleSheet("background-color: #4096d8; color:#FFFFFF;")

    def Creacion_Carpetas(self):
        rutas_a_verificar = [
            self.variables.ruta_Trabajos_kwe,
            self.variables.ruta_original_kwe,
            self.variables.ruta_errores_kwe,
            self.variables.ruta_exitosos_kwe
        ]
        todas_existen = all(os.path.exists(ruta) for ruta in rutas_a_verificar)
        if not todas_existen:
            for ruta in rutas_a_verificar:
                if not os.path.exists(ruta):
                    os.makedirs(ruta, exist_ok=True)
            
    def Cerrar(self, checked=False):
        self.close()
    
    def Minimizar(self, checked=False):
        self.showMinimized()
    
    def Cargar(self, checked=False):
        self.Creacion_Carpetas()
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
        os.chdir(self.variables.root_directory_system)
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly | QFileDialog.Option.HideNameFilterDetails | QFileDialog.Option.DontResolveSymlinks

        selected_filter = "Hojas de Excel (*.xlsx);;Todos los archivos (*)"
        
        try:
            file_names, _ = QFileDialog.getOpenFileNames(self, "Selecciona archivo(s)", "", selected_filter, options=options)
            for nombre_archivo in file_names:
                shutil.move(nombre_archivo, self.variables.ruta_Trabajos_kwe)
        except:
            pass
            
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def ComenzarProceso(self, checked=False):
        if self.ventKWESTE.casilla_ejecucionAutomaticaDB.isChecked():
            controlador_bucle = BuclePeriodicidadController(
                concesionario="Kenworth DAF del Este",
                rutaArchivo=Variables().help_directory,
                nombreArchivo=Variables().nombreDocumentoTiemposEjecucion
            )
            concesionario_existe = controlador_bucle.comprobarDocumentoTiempos()
            
            if concesionario_existe:
                print("Concesionario validado con éxito. Preparando el hilo...")
                self.hiloAutomaticoDB.set_controlador(controlador_bucle)
                self.hiloAutomaticoDB.start()
            else:
                print("No se pudo iniciar el proceso: El documento no existe o el concesionario no está en el JSON.")

        if self.Hilo.isRunning():
            self.Hilo.requestInterruption()
        else:
            self.Hilo.start()

    def eliminar(self, checked=False):
        carpeta_contenido_eliminar = os.listdir(self.variables.ruta_exitosos_kwe)
        for archivo in carpeta_contenido_eliminar:
            try:
                archivo_completo = os.path.join(self.variables.ruta_exitosos_kwe, archivo)
                os.remove(archivo_completo)
            except:
                pass

    def RemoveProcessed(self, checked=False):
        self.Creacion_Carpetas()
        ruta_trabajos_procesados = os.listdir(self.variables.ruta_exitosos_kwe)
        if len(ruta_trabajos_procesados) == 0:
            Mensajes_Alertas(None, None, None, None, botones=[("Aceptar", self.Aceptar_callback)]).Eliminar_vacio
        else:
            Mensajes_Alertas(None, None, None, None, botones=[("Eliminar", self.eliminar)]).Eliminar_lleno
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def Ayuda(self, checked=False):
        Mensajes_Alertas(
            "Información de Ayuda",
            'Si tienes problemas con la aplicación debido a que no sabes como guardar tus archivos de excel para que puedan ser transformados.\nPuedes ver el manual de usuario dando click en el boton de "Ver"',
            QMessageBox.Icon.Information,
            None,
            botones=[("Aceptar", self.Aceptar_callback), ("Ver", self.Ayuda_callback)]
        ).Apartado_Ayuda
