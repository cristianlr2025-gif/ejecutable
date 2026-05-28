from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6 import *
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.mensajes_alertas import Mensajes_Alertas
from...ventanaspy.FormularioProgramacionAutomatica import Ui_formularioTiemposProgramacion
from ...globalModulesShare.documentos_json import *

class ProgramacionTiemposEjecucion(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_formularioTiemposProgramacion()
        self.ui.setupUi(self)
        self.setWindowTitle("Programación de Tiempos de Ejecución")
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self.ui.btn_btn_botonesAcciones.accepted.connect(self.aceptar)
        self.ui.btn_btn_botonesAcciones.rejected.connect(self.close)
        self.ui.rb_kenworthdafdeleste.toggled.connect(self.seleccionkenworthdafdeleste)
        self.ui.rb_kenworthsonora.toggled.connect(self.seleccionkenworthsonora)
        self.ui.rb_kenworthriobravo.toggled.connect(self.seleccionkenworthriobravo)
        self.mostrarDatosEnFormulario()
        
    def seleccionkenworthdafdeleste(self, checked):
        self.manejar_cambio_reporte(checked)
    
    def seleccionkenworthsonora(self, checked):
        self.manejar_cambio_reporte(checked)
        
    def seleccionkenworthriobravo(self, checked):
        self.manejar_cambio_reporte(checked)
        
    def manejar_cambio_reporte(self, checked):
        if checked:
            documento, existe = self.comprobarDocumentoTiempos()
            if existe:
                nombreBoton = self.obtenerNombreBotonSeleccionado()
                self.mostrarDatosEnFormulario(datos=documento, concesionario=nombreBoton)
        
    def obtenerNombreBotonSeleccionado(self):
        radio_buttons = self.ui.cajaGrupo_concesionarios.findChildren(QRadioButton)
        boton_activo = next((rb for rb in radio_buttons if rb.isChecked()), None)
        return boton_activo.text() if boton_activo else None
    
    def mostrarDatosEnFormulario(self, datos=None, concesionario=None):
        if datos is None:
            return
            
        config_reporte = None
        if isinstance(datos, list):
            config_reporte = next((item for item in datos if item.get("concesionario") == concesionario), None)
        elif isinstance(datos, dict):
            config_reporte = datos
        
        if not config_reporte:
            Mensajes_Alertas(
                "Configuración no encontrada",
                "No se encontró la configuración para el concesionario: " + concesionario,
                QMessageBox.Icon.Information, 
                None,
                botones=[
                    ("Aceptar", self.Aceptar_callback)
                ]
            ).mostrar
            return
        self.ui.tiempo_tiempoInicio.setTime(QTime.fromString(config_reporte['fechaInicio'], "HH:mm:ss"))
        self.ui.tiempo_tiempoFinal.setTime(QTime.fromString(config_reporte['fechaFin'], "HH:mm:ss"))
        self.ui.numeros_horas.setValue(config_reporte['periodoEjecucionHoras'])
        self.ui.numeros_minutos.setValue(config_reporte['periodoEjecucionMinutos'])
        
    def aceptar(self):
        try:
            # 1. Validar la selección del concesionario
            nombreConcesionario = self.obtenerNombreBotonSeleccionado()
            if not nombreConcesionario:
                raise ValueError("Debe seleccionar un concesionario.")

            # 2. Consultamos el estado actual del archivo JSON utilizando tu método existente
            documentoAnterior, existe = self.comprobarDocumentoTiempos()

            # Nos aseguramos de que siempre sea una lista manipulable
            if not isinstance(documentoAnterior, list):
                documentoAnterior = []

            # Extraemos los valores de la UI de tiempos
            fechaInicio = self.ui.tiempo_tiempoInicio.time().toString("HH:mm:ss")
            fechaFin = self.ui.tiempo_tiempoFinal.time().toString("HH:mm:ss")
            horas = self.ui.numeros_horas.value()
            minutos = self.ui.numeros_minutos.value()

            # 3. EVALUACIÓN DE LA LÓGICA

            # CASO 1: Si la lista está completamente vacía [] -> AGREGAR PRIMER REGISTRO
            if len(documentoAnterior) == 0:
                primer_objeto = {
                    "id": "1",
                    "concesionario": nombreConcesionario,
                    "fechaInicio": fechaInicio,
                    "fechaFin": fechaFin,
                    "periodoEjecucionHoras": horas,
                    "periodoEjecucionMinutos": minutos
                }
                creacion_json(
                    ruta = Variables().help_directory,
                    nombre = Variables().nombreDocumentoTiemposEjecucion,
                    objeto = primer_objeto
                ).agregar_json  # Usamos agregar_json para manejar listas en el archivo
                print(f"Lista vacía. Se agregó el primer concesionario: {nombreConcesionario}")
                
            # CASO 2: Si la lista ya contiene registros previos
            else:
                concesionario_encontrado = False
                
                # Iteramos sobre la lista para buscar si el concesionario ya está registrado
                for registro in documentoAnterior:
                    if registro.get("concesionario") == nombreConcesionario:
                        # LOGICA DE ACTUALIZACIÓN DIRECTA:
                        id_registro = registro['id']
                        filtro_id = {"id": str(id_registro)}
                        
                        datos_actualizados = {
                            "id": str(id_registro),
                            "concesionario": nombreConcesionario,
                            "fechaInicio": fechaInicio,
                            "fechaFin": fechaFin,
                            "periodoEjecucionHoras": horas,
                            "periodoEjecucionMinutos": minutos
                        }
                        
                        # Ejecutamos la actualización en el archivo pasando el filtro ID
                        creacion_json(
                            ruta = Variables().help_directory,
                            nombre = Variables().nombreDocumentoTiemposEjecucion,
                            objeto = filtro_id
                        ).actualizar_datos(datos_actualizados)
                        
                        concesionario_encontrado = True
                        print(f"Se actualizaron los tiempos en JSON para: {nombreConcesionario}")
                        break
                
                # Si terminó de buscar y NO encontró al concesionario -> LO AGREGA AL FINAL CON UN NUEVO ID
                if not concesionario_encontrado:
                    nuevo_id = str(len(documentoAnterior) + 1)
                    
                    nuevo_objeto = {
                        "id": nuevo_id,
                        "concesionario": nombreConcesionario,
                        "fechaInicio": fechaInicio,
                        "fechaFin": fechaFin,
                        "periodoEjecucionHoras": horas,
                        "periodoEjecucionMinutos": minutos
                    }
                    creacion_json(
                        ruta = Variables().help_directory,
                        nombre = Variables().nombreDocumentoTiemposEjecucion,
                        objeto = nuevo_objeto
                    ).agregar_json
                    print(f"No existía el concesionario. Se agregó {nombreConcesionario} como nuevo registro.")

            # 4. Mensaje de Éxito y Cierre de Ventana
            Mensajes_Alertas(
                "Programación de Tiempos de Ejecución",
                "Los tiempos de ejecución se han programado y actualizado correctamente.",
                QMessageBox.Icon.Information, 
                None,
                botones=[
                    ("Aceptar", self.Aceptar_callback)
                ]
            ).mostrar
            
            self.close()

        except Exception as e:
            print(f"Error al guardar la configuración: {e}")    
            Mensajes_Alertas(
                "Error",
                f"Ocurrió un error al programar los tiempos de ejecución.\nDetalle: {e}",
                QMessageBox.Icon.Critical,
                None,
                botones=[
                    ("Aceptar", self.Aceptar_callback)
                ]
            ).mostrar
        
    def comprobarDocumentoTiempos(self):
        rutaDelDocumento = Variables().help_directory
        nombreDelDocumento = Variables().nombreDocumentoTiemposEjecucion
        documento = creacion_json(
            ruta = rutaDelDocumento,
            nombre = nombreDelDocumento,
            objeto = None
        ).comprobar_existencia
        if documento:
            return documento, True
        else:
            return documento, False
    
    def Aceptar_callback(self):
        self.close()