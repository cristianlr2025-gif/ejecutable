import os
import shutil
import subprocess
import sys
from webbrowser import *

from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtCore import QPointF, Qt, pyqtSignal
from PyQt6.QtGui import QBrush, QColor, QIcon, QPixmap
from PyQt6.QtWidgets import *

# Módulos del ecosistema KREI
from ..globalModulesShare.ContenedorVariables import Variables
from ..globalModulesShare.Inicio_FechaMovimiento import *
from ..globalModulesShare.mensajes_alertas import Mensajes_Alertas
from ..globalModulesShare.resources import *
from ..ventanaspy.V_KREI import *

# IMPORTACIÓN DEL NUEVO ARCHIVO MODULAR
from .Hilos_KREI import trabajohilo


class Home_KREI(QMainWindow, QDialog):
    closed = pyqtSignal()

    def __init__(self):
        super(Home_KREI, self).__init__()
        self.variables = Variables()
        
        # Iconos y recursos visuales
        Icon_Cerrar = QIcon(":/Source/Icon_Close.png")
        Icon_Minimizar = QIcon(":/Source/Icon_Minimize.png")
        Icon_Help = QIcon(":/Source/Icon_Help.png")
        Icon_Delete = QIcon(":/Source/Icon_Delete.png")
        Icon_Proccess = QIcon(":/Source/Icon_Proccess.png")
        Icon_Upload = QIcon(":/Source/Icon_Upload.png")
        logo = QPixmap(":/Source/LOGOKREI.png")
        
        self.setWindowIcon(QIcon(":/Source/LOGO_KREI_3.ico"))
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self.Creacion_Carpetas()
        self.Ventana = Ui_Kenworth_KREI()
        self.Ventana.setupUi(self)
        
        # Asignación visual a componentes
        self.Ventana.lblLogoKWKREI.setPixmap(logo)
        self.Ventana.btc_btc_Cerrar.setIcon(Icon_Cerrar)
        self.Ventana.btc_btc_Minimizar.setIcon(Icon_Minimizar)
        self.Ventana.btn_btn_Ayuda.setIcon(Icon_Help)
        self.Ventana.btn_btn_Eliminar.setIcon(Icon_Delete)
        self.Ventana.btn_btn_Eliminar.setIconSize(QtCore.QSize(24, 24))
        self.Ventana.btn_btn_Comenzar.setIcon(Icon_Proccess)
        self.Ventana.btn_btn_Comenzar.setIconSize(QtCore.QSize(24, 24))
        self.Ventana.btn_btn_Subir.setIcon(Icon_Upload)
        self.Ventana.btn_btn_Subir.setIconSize(QtCore.QSize(24, 24))
        
        # Instancia del hilo importado y enlaces de eventos
        self.Hilo = trabajohilo()
        self.Asignar_Eventos()
        self.Asignar_Senales_Hilo()
        
        self.variables.actualizar_fecha_movimiento()
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def Asignar_Eventos(self):
        self.Ventana.btn_btn_Subir.clicked.connect(self.Cargar)
        self.Ventana.btn_btn_Comenzar.clicked.connect(self.ComenzarProceso)
        self.Ventana.btn_btn_Eliminar.clicked.connect(self.RemoveProcessed)
        self.Ventana.btn_btn_Ayuda.clicked.connect(self.Ayuda)
        self.Ventana.btc_btc_Cerrar.clicked.connect(self.Cerrar)
        self.Ventana.btc_btc_Minimizar.clicked.connect(self.Minimizar)
        self.Ventana.btn_btn_Errores.clicked.connect(self.abrir_ruta_errores)
        self.Ventana.btn_btn_Originales.clicked.connect(self.abrir_ruta_originales)
        self.Ventana.btn_btn_Procesados.clicked.connect(self.abrir_ruta_procesados)
        self.Ventana.actionFechaMovimiento.triggered.connect(self.FechaMovimiento)

    def Asignar_Senales_Hilo(self):
        self.Hilo.signal.connect(self.mensajeTrabajoTerminado)
        self.Hilo.signalDocumentosErroneos.connect(self.mensajeArchivoErroneo)
        self.Hilo.signalNombreArchivo.connect(self.nombreArchivoTrabajando)
        self.Hilo.signalShowTrabajos.connect(self.Show_Data_Trabajos)
        self.Hilo.signalShowProcesados.connect(self.Show_Data_Procesado)

    def closeEvent(self, event):
        super().closeEvent(event)
        self.closed.emit()

    def FechaMovimiento(self,   checked=False):
        self.ventana_obj = Home_DateMovement()
        self.ventana_obj.show()

    def Cerrar(self, checked=False):
        self.close()

    def Minimizar(self, checked=False):
        self.showMinimized()

    def abrir_ruta_errores(self, checked=False):
        self.Creacion_Carpetas()
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        file_path, _ = QFileDialog.getOpenFileNames(self, 'Abrir Archivo Excel', self.variables.ruta_errores_krei, 'Excel Archivos (*.xlsx);; CSV Archivos (*.csv)', options=options)
        if file_path:
            self._abrir_en_excel(file_path)
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def abrir_ruta_originales(self, checked=False):
        self.Creacion_Carpetas()
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        file_path, _ = QFileDialog.getOpenFileNames(self, 'Abrir Archivo Excel', self.variables.ruta_original_krei, 'Excel Archivos (*.xlsx);; CSV Archivos (*.csv)', options=options)
        if file_path:
            self._abrir_en_excel(file_path)
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def abrir_ruta_procesados(self, checked=False):
        self.Creacion_Carpetas()
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly
        file_path, _ = QFileDialog.getOpenFileNames(self, 'Abrir Archivo Excel', self.variables.ruta_exitosos_krei, 'Excel Archivos (*.xlsx);; CSV Archivos (*.csv)', options=options)
        if file_path:
            self._abrir_en_excel(file_path)
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def _abrir_en_excel(self, file_paths):
        try:
            for path in file_paths:
                subprocess.Popen(['start', 'excel', path], shell=True)
        except Exception as e:
            Mensajes_Alertas(
                "Error",
                f"Error al abrir el documento.\n{e}",
                QMessageBox.Icon.Warning,
                None,
                botones=[("Aceptar", self.Aceptar_callback)]
            ).mostrar

    def Creacion_Carpetas(self):
        rutas_a_verificar = [
            self.variables.ruta_Trabajos_krei,
            self.variables.ruta_original_krei,
            self.variables.ruta_errores_krei,
            self.variables.ruta_exitosos_krei
        ]
        for ruta in rutas_a_verificar:
            if not os.path.exists(ruta):
                os.makedirs(ruta, exist_ok=True)

    def Cargar(self, checked=False):
        self.Creacion_Carpetas()
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
        os.chdir(self.variables.route_kwkrei)
        
        options = QFileDialog().options()
        options |= QFileDialog.Option.ReadOnly | QFileDialog.Option.HideNameFilterDetails | QFileDialog.Option.DontResolveSymlinks
        selected_filter = "Hojas de Excel (*.xlsx);;Todos los archivos (*)"
        
        try:
            file_names, _ = QFileDialog.getOpenFileNames(self, "Selecciona archivo(s)", "", selected_filter, options=options)
            for nombre_archivo in file_names:
                shutil.move(nombre_archivo, self.variables.ruta_Trabajos_krei)
        except:
            pass
            
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def eliminar(self, checked=False):
        carpeta_contenido_eliminar = os.listdir(self.variables.ruta_exitosos_krei)
        for archivo in carpeta_contenido_eliminar:
            try:
                archivo_completo = os.path.join(self.variables.ruta_exitosos_krei, archivo)
                os.remove(archivo_completo)
            except:
                pass

    def RemoveProcessed(self, checked=False):
        self.Creacion_Carpetas()
        ruta_trabajos_procesados = os.listdir(self.variables.ruta_exitosos_krei)
        if len(ruta_trabajos_procesados) == 0:
            Mensajes_Alertas(None, None, None, None, botones=[("Aceptar", self.Aceptar_callback)]).Eliminar_vacio
        else:
            Mensajes_Alertas(None, None, None, None, botones=[("Eliminar", self.eliminar)]).Eliminar_lleno
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def Show_Data_Trabajos(self, checked=False):
        archivos_para_mostrar = os.listdir(self.variables.ruta_Trabajos_krei)
        self.Ventana.Tabla_Cola.setRowCount(len(archivos_para_mostrar))
        self.Ventana.Tabla_Cola.setColumnCount(1)
        self.Ventana.Tabla_Cola.setHorizontalHeaderLabels(["Nombre del archivo"])
        self.Ventana.Tabla_Cola.setStyleSheet("color:#000000;")
        
        for fila, archivo in enumerate(archivos_para_mostrar):
            elemento = QTableWidgetItem(archivo)
            elemento.setFlags(QtCore.Qt.ItemFlag.ItemIsSelectable | QtCore.Qt.ItemFlag.ItemIsEnabled)
            elemento.setForeground(QBrush(QColor(0, 0, 0)))
            self.Ventana.Tabla_Cola.setItem(fila, 0, elemento)
            
        header = self.Ventana.Tabla_Cola.horizontalHeader()
        header.setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch)
        header.setStyleSheet("background-color:#4096d8; color:#FFFFFF;")
        self.Ventana.Tabla_Cola.verticalHeader().setStyleSheet("background-color:#4096d8; color:#FFFFFF;")

    def Show_Data_Procesado(self, checked=False):
        archivos_para_mostrar = os.listdir(self.variables.ruta_exitosos_krei)
        self.Ventana.Tabla_Procesado.setRowCount(len(archivos_para_mostrar))
        self.Ventana.Tabla_Procesado.setColumnCount(1)
        self.Ventana.Tabla_Procesado.setHorizontalHeaderLabels(["Nombre del archivo"])
        self.Ventana.Tabla_Procesado.setStyleSheet("color:#000000;")
        
        for fila, archivo in enumerate(archivos_para_mostrar):
            elemento = QTableWidgetItem(archivo)
            elemento.setFlags(QtCore.Qt.ItemFlag.ItemIsSelectable | QtCore.Qt.ItemFlag.ItemIsEnabled)
            elemento.setForeground(QBrush(QColor(0, 0, 0)))
            self.Ventana.Tabla_Procesado.setItem(fila, 0, elemento)
            
        header = self.Ventana.Tabla_Procesado.horizontalHeader()
        header.setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch)
        header.setStyleSheet("background-color:#4096d8; color:#FFFFFF;")
        self.Ventana.Tabla_Procesado.verticalHeader().setStyleSheet("background-color: #4096d8; color:#FFFFFF;")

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

    def mensajeArchivoErroneo(self, mensaje=None, detalle=None):
        explicacion_error = (
            "Cuando el sistema muestra un error como este, existen algunos factores que se tienen que tomar en cuenta:\n"
            "1.- El nombre del documento no tiene la nomenclatura correcta.\n"
            "2.- El documento original no contiene las columnas a trabajar o su contenido es incorrecto.\n"
            "3.- El documento no es el correcto o está corrupto."
        )
        if detalle is not None:
            explicacion_error += f"\nDetalles del error:\n{detalle}"

        Mensajes_Alertas(
            "Errores durante el proceso",
            f'Los documentos que no se lograron procesar son:\n{mensaje}\nLa ruta de los errores es:\n {self.variables.ruta_errores_krei}',
            QMessageBox.Icon.Critical,
            explicacion_error,
            botones=[("Aceptar", self.Aceptar_callback)]
        ).mostrar
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def nombreArchivoTrabajando(self, nombre):
        if nombre != "":
            self.Ventana.lbl_TrabajandoCon.setText('Trabajando Con:')
            self.Ventana.lbl_NombreReporte.setText(f'{nombre}')
        else:
            self.Ventana.lbl_TrabajandoCon.setText('TERMINADO')
            self.Ventana.lbl_NombreReporte.setText('')
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()

    def Ayuda(self, checked=False):
        Mensajes_Alertas(
            "Información de Ayuda",
            'Si tienes problemas con la aplicación debido a que no sabes cómo guardar tus archivos de Excel para que puedan ser transformados.\nPuedes ver el manual de usuario dando click en el botón de "Ver"',
            QMessageBox.Icon.Information,
            None,
            botones=[("Aceptar", self.Aceptar_callback), ("Ver", self.Ayuda_callback)]
        ).Apartado_Ayuda

    def Aceptar_callback(self, checked=False):
        pass

    def Ayuda_callback(self, checked=False):
        open_new(self.variables.pdf)

    def mousePressEvent(self, event):
        if event.buttons() & Qt.MouseButton.LeftButton:
            self.drag_start_position = event.globalPosition() - QPointF(self.pos())
    
    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.MouseButton.LeftButton:
            if self.drag_start_position is not None:
                new_pos = event.globalPosition() - self.drag_start_position
                self.move(new_pos.toPoint())

    def ComenzarProceso(self, checked=False):
        if self.Hilo.isRunning():
            self.Hilo.requestInterruption()
        else:
            self.Hilo.start()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    Ventana = Home_KREI()
    Ventana.show()
    sys.exit(app.exec_())