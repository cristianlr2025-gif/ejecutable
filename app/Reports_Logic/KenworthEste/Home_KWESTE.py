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
from webbrowser import *
from ..globalModulesShare.ContenedorVariables import Variables
from ..globalModulesShare.Inicio_FechaMovimiento import *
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
        # self.hiloAutomaticoDB = EjecucionAutomaticaDBThread()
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

        self.Hilo.signal.connect(self.mensajeTrabajoTerminado)
        self.Hilo.signalDocumentosErroneos.connect(self.mensajeArchivoErroneo)
        self.Hilo.signalNombreArchivo.connect(self.nombreArchivoTrabajando)
        self.Hilo.signalShowTrabajos.connect(self.Show_Data_Trabajos)
        self.Hilo.signalShowProcesados.connect(self.Show_Data_Procesado)

        # self.hiloAutomaticoDB.signal.connect(self.mensajeTrabajoTerminado)
        # self.hiloAutomaticoDB.signalDocumentosErroneos.connect(self.mensajeArchivoErroneo)
        # self.hiloAutomaticoDB.signalNombreArchivo.connect(self.nombreArchivoTrabajando)
        # self.hiloAutomaticoDB.signalShowTrabajos.connect(self.Show_Data_Trabajos)
        # self.hiloAutomaticoDB.signalShowProcesados.connect(self.Show_Data_Procesado)

        self.variables.actualizar_fecha_movimiento()
        self.Show_Data_Trabajos()
        self.Show_Data_Procesado()
    
    def closeEvent(self, event):
        super().closeEvent(event)
        self.closed.emit()

    def Aceptar_callback(self, clic=False):
        pass
    
    def Ayuda_callback(self):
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
        # if self.ventKWESTE.casilla_ejecucionAutomaticaDB.isChecked():
        #     self.conn, self.cursor = ConexionDB().conectarDB()
        #     if self.conn is not None and self.cursor is not None:
        #         if self.hiloAutomaticoDB.isRunning():
        #             self.hiloAutomaticoDB.requestInterruption()
        #         else:
        #             self.hiloAutomaticoDB.set_connection(self.conn, self.cursor)
        #             self.hiloAutomaticoDB.start()
        #     else:
        #         pass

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
            "CDEFS.xlsx" : kwe.ComprasDetalladoFactSitic,
            "NCPDFS.xlsx" : kwe.NotasCargoProveedor,
            "NCRFS.xlsx" : kwe.NcrFactSitic,
            "FFS.xlsx" : kwe.FacturasFactSat,
            "NCFS.xlsx" : kwe.NotaCreditoFactSat,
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

# class EjecucionAutomaticaDBThread(QThread):
#     signal = pyqtSignal()
#     signalDocumentosErroneos = pyqtSignal(str, str)
#     signalShowTrabajos = pyqtSignal()
#     signalShowProcesados = pyqtSignal()
#     signalNombreArchivo =  pyqtSignal(str)

#     def __init__(self):
#         super().__init__()
#         self.reportesProcesados = []
#         self.variables = Variables()
#         self.conn = None
#         self.cursor = None

#     def set_connection(self, conn, cursor):
#         self.conn = conn
#         self.cursor = cursor
#         if self.conn is not None and self.cursor is not None:
#             print("Conexión recibida correctamente en el hilo de EjecucionAutomaticaDB")
#         else:
#             print("No se recibió una conexión válida en el hilo de EjecucionAutomaticaDB")

#     def run(self):
#         import pandas as pd
#         import concurrent.futures
#         import os
#         import shutil
#         kwe = KenworthConnect()

#         diccionarioProcedimientosDB = {
#             'FacturaVentasRefacciones': {
#                 'nombre_archivo': 'RE.xlsx',
#                 'query': """
#                 SET NOCOUNT ON;
#                 EXEC [ReportesSP].[ReportesSPVentasDetallado]
#                 @TiposDoctos = NULL,
#                 @IncluyeCores = 1,
#                 @AfectarUtilidad = 0,
#                 @Departamentos = '1',
#                 @ArticulosCat = NULL,
#                 @Articulos = NULL,
#                 @SeriesFacturas = NULL,
#                 @SeriesNotasCredito = NULL,
#                 @Sucursales = NULL,
#                 @IdCliente = NULL,
#                 @Vendedores = NULL,
#                 @FechaDoctoRangoIni = '2026-04-01',
#                 @FechaDoctoRangoFin = '2026-04-30',
#                 @FormatoQuery = 1,
#                 @RegresarComoQuery = 0,
#                 @Unidades = 0,
#                 @FormaPago = NULL,
#                 @IdMoneda = NULL,
#                 @IdArticuloClasTipo = NULL,
#                 @IdTipoGrupo = NULL,
#                 @SoloCteFlotDep = 0,
#                 @ConverteoFiltra = 'C',
#                 @IncluirCostosContabilidad = 0,
#                 @ConsultaReporteInventario = 1,
#                 @Tabla = NULL,
#                 @Tabla2 = NULL,
#                 @SaleForceService = 0,
#                 @SalesI = 0,
#                 @IndicadorETL = 0,
#                 @IntercambiarCtePxCteS = 0,
#                 @IdUsuarioActual = 11604,
#                 @IdSucursalActual = 21,
#                 @IdsGruposClientes = NULL,
#                 @RegresarFiltrosGenerales = 0
#             """,
#                 'funcion': kwe.Refacciones
#             },
#             # 'VentaServicioDetallado': {
#             #     'archivo': 'SDE.xlsx',
#             #     'query': """
#             #     SET NOCOUNT ON;
#             #     EXEC [ReportesSP].[VentasServicioSA]
#             #     @IdCliente='',
#             #     @IdSucursal='',
#             #     @FechaInicial='20260401',
#             #     @FechaFinal='20260430',
#             #     @Cores=0,
#             #     @VentaInterna=1,
#             #     @TipoConsulta=1,
#             #     @Articulo='',
#             #     @FormaPago=NULL,
#             #     @IdMoneda=1,
#             #     @IdArea='',
#             #     @TipoServicio='',
#             #     @IncluirNC=1,
#             #     @TablaTemp='',
#             #     @MonedaSeleccionada=0,
#             #     @IncluirMovtosConta=0,
#             #     @IncluirTrabajoTec=0,
#             #     @IncluirTrabFact=0,
#             #     @VIIgualDepto=1,
#             #     @IdUsuarioActual=NULL,
#             #     @IdSucursalActual=NULL,
#             #     @IncluirCitas=0,
#             #     @VIIgualDeptoDifSuc=0
#             # """,
#             #     'funcion': kwe.ServicioDetallado
#             # },
#             # 'Credito': {
#             #     'archivo': 'CE.xlsx',
#             #     'query': """
#             #     SET NOCOUNT ON;
#             #     EXEC [ReportesSP].[ClientesVencimientos]
#             #     @Clientes = NULL,
#             #     @Actual = 0,
#             #     @Fecha = '20260429',
#             #     @IdMoneda = 0,
#             #     @IdVendedor = NULL,
#             #     @IdSucursal = NULL,
#             #     @Cores = NULL,
#             #     @Col1 = 30,
#             #     @Col2 = 60,
#             #     @Col3 = 90,
#             #     @DiasVencido = 0,
#             #     @SaldoaFavor = 1,
#             #     @TipoReporte = 0,
#             #     @Departamento = '1, 2, 5',
#             #     @InsertarCIC = 0,
#             #     @SaldosFavorFContado = 0,
#             #     @TipoDoctos = '2, 6',
#             #     @IncluirGrupo = 0,
#             #     @Grupos = NULL,
#             #     @IdComprobacion = NULL,
#             #     @EnviarReporte = 0,
#             #     @IdSucursalResponsable = NULL,
#             #     @IncluirRequisContado = 0,
#             #     @RegresarFiltros = 0,
#             #     @TablaIndidcadores = 0,
#             #     @TablConciliacion = NULL,
#             #     @FormaPago = '',
#             #     @SoloDF = 0,
#             #     @SaleForceService = 0""",
#             #     'funcion': kwe.Credito
#             # }
#         }
        
#         self.datasets = {} # Diccionario para guardar cada dataset
#         errores = []
#         detalle_errores = []
        
#         def ejecutar_procedimiento(nombreProc, info):
#             nombre_archivo = info['nombre_archivo']
#             queryProc = info['query']
#             funcion = info['funcion']
#             try:
#                 self.signalNombreArchivo.emit(nombre_archivo)
#                 # Cada hilo requiere su propia conexión para evitar bloqueos
#                 conn, cursor = ConexionDB().conectarDB()
#                 if conn is None:
#                     raise Exception("No se pudo conectar a la base de datos.")
                
#                 df = pd.read_sql(queryProc, conn)
#                 conn.commit()

#                 # Se envía el nombre del archivo y el dataset directamente a la función
#                 funcion(nombre_archivo, df)

#                 self.Comprobacion_Originales(nombre_archivo)
#                 self.signalShowTrabajos.emit()
#                 self.signalShowProcesados.emit()
                
#                 return nombre_archivo, df, None
#             except Exception as e:
#                 self.Comprobacion_Errores(nombre_archivo)
#                 self.signalShowTrabajos.emit()
#                 self.signalShowProcesados.emit()
#                 return nombre_archivo, None, str(e)
#             finally:
#                 if 'cursor' in locals() and cursor:
#                     try: cursor.close()
#                     except: pass
#                 if 'conn' in locals() and conn:
#                     try: conn.close()
#                     except: pass

#         with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
#             futuros = {executor.submit(ejecutar_procedimiento, k, v): k for k, v in diccionarioProcedimientosDB.items()}
#             for futuro in concurrent.futures.as_completed(futuros):
#                 nombreProc, df, error = futuro.result()
#                 if error:
#                     errores.append(nombreProc)
#                     detalle_errores.append(f"{nombreProc}: {error}")
#                 else:
#                     self.datasets[nombreProc] = df
#                     self.reportesProcesados.append(nombreProc)
                
#         try:
#             self.cursor.close()
#             self.conn.close()
#         except Exception:
#             pass
            
#         print("Reportes Procesados DB:", self.reportesProcesados)
#         self.signalNombreArchivo.emit("")
#         if errores:
#             mensaje = ""
#             x = 1
#             for i in errores:
#                 mensaje += f'{x}.- {i}\n'
#                 x += 1
#             self.signalDocumentosErroneos.emit(mensaje, "\n".join(detalle_errores))
#         else:
#             self.signal.emit()

#     def Comprobacion_Originales(self, file_name):
#         import os, shutil
#         ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
#         destino_archivoOriginal = os.path.join(self.variables.ruta_original_kwe, file_name)
#         if os.path.exists(ruta_origen):
#             if not os.path.exists(destino_archivoOriginal):
#                 shutil.move(ruta_origen, self.variables.ruta_original_kwe)
#             else:
#                 os.remove(destino_archivoOriginal)
#                 shutil.move(ruta_origen, self.variables.ruta_original_kwe)

#     def Comprobacion_Errores(self, file_name):
#         import os, shutil
#         ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
#         destino_archivoOriginal = os.path.join(self.variables.ruta_errores_kwe, file_name)
#         if os.path.exists(ruta_origen):
#             if not os.path.exists(destino_archivoOriginal):
#                 shutil.move(ruta_origen, self.variables.ruta_errores_kwe)
#             else:
#                 os.remove(destino_archivoOriginal)
#                 shutil.move(ruta_origen, self.variables.ruta_errores_kwe)
        
