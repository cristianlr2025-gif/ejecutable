from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6 import *
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.mensajes_alertas import Mensajes_Alertas
from...ventanaspy.FiltrosReportesAutonomos import Ui_formularioFiltros
from ...globalModulesShare.documentos_json import *

class FiltrosReportesAutonomosController(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_formularioFiltros()
        self.ui.setupUi(self)
        hoy = QDate.currentDate()
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.ui.btn_btn_boxSeleccion.accepted.connect(self.aceptar)
        self.ui.btn_btn_boxSeleccion.rejected.connect(self.close)
        # AMBAS FECHAS
        self.ui.rb_facturasdeventasderefacciones.toggled.connect(self.toggle_facturasdeventasderefacciones)
        self.ui.rb_backorderrefacciones.toggled.connect(self.toggle_backorder)
        self.ui.rb_comprasdetallado.toggled.connect(self.toggle_comprasdetallado)
        self.ui.rb_notascreditoproveedores.toggled.connect(self.toggle_notascreditoproveedores)
        self.ui.rb_controlcores.toggled.connect(self.toggle_controlcores)
        self.ui.rb_ordenesdeservicio.toggled.connect(self.toggle_ordenesdeservicio)
        self.ui.rb_trabajosporestado.toggled.connect(self.toggle_trabajosporestado)
        self.ui.rb_trabajosportecnicofacturados.toggled.connect(self.toggle_trabajosportecnicofacturados)
        self.ui.rb_ventasdeserviciodetallado.toggled.connect(self.toggle_ventasdeserviciodetallado)
        self.ui.rb_pagosdefacturasdeclientes.toggled.connect(self.toggle_pagosdefacturasdeclientes)
        self.ui.rb_resultadosfinancieros.toggled.connect(self.toggle_resultadosfinancieros)
        self.ui.rb_inventariounidades.toggled.connect(self.toggle_inventariounidades)
        self.ui.rb_ventasperdidas.toggled.connect(self.toggle_ventasperdidas)
        # FECHA FINAL
        self.ui.rb_credito.toggled.connect(self.toggle_credito)
        self.ui.rb_inventariocosteado.toggled.connect(self.toggle_inventariocosteado)
        self.ui.rb_salidasenvale.toggled.connect(self.toggle_salidasenvale)
        # FECHA INICIAL
        self.ui.rb_reporteinventarios.toggled.connect(self.toggle_reporteinventarios)
        # SIN FILTRO DE FECHA
            
    def toggle_backorder(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_comprasdetallado(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_controlcores(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_facturasdeventasderefacciones(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_inventariounidades(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_notascreditoproveedores(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_ordenesdeservicio(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_pagosdefacturasdeclientes(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_reporteinventarios(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_resultadosfinancieros(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_trabajosporestado(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_trabajosportecnicofacturados(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_ventasdeserviciodetallado(self, checked):
        self.manejar_cambio_reporte(checked)
    def toggle_ventasperdidas(self, checked):
        self.manejar_cambio_reporte(checked)
    # SOLO FECHA FINAL
    def toggle_salidasenvale(self, checked):
        self.ui.txt_fechaInicial.setVisible(not checked)
        self.ui.fecha_fechaInicial.setVisible(not checked)
        # Llamamos al cargador inteligente
        self.manejar_cambio_reporte(checked)

    def toggle_credito(self, checked):
        self.ui.txt_fechaInicial.setVisible(not checked)
        self.ui.fecha_fechaInicial.setVisible(not checked)
        self.manejar_cambio_reporte(checked)

    def toggle_inventariocosteado(self, checked):
        self.ui.txt_fechaInicial.setVisible(not checked)
        self.ui.fecha_fechaInicial.setVisible(not checked)
        self.manejar_cambio_reporte(checked)
        
    def manejar_cambio_reporte(self, checked):
        if checked:
            documento, estado = self.comprobacionArchivoConfiguracion()
            if estado:
                nombreBoton = self.obtenerNombreBotonSeleccionado()
                self.cargarConfiguracionFiltros(datos=documento, reporte=nombreBoton)
        
    def obtenerNombreBotonSeleccionado(self):
        radio_buttons = self.ui.cajaGrupo_Reportes.findChildren(QRadioButton)
        boton_activo = next((rb for rb in radio_buttons if rb.isChecked()), None)
        return boton_activo.text() if boton_activo else None

    def aceptar(self):
        try:
            fechaInicial = self.ui.fecha_fechaInicial.date().toString("dd-MM-yyyy")
            fechaFinal = self.ui.fecha_FechaFinal.date().toString("dd-MM-yyyy")
            boton_act = self.obtenerNombreBotonSeleccionado()
            nombre_reporte = boton_act or ""

            # 1. Consultamos el estado actual del archivo JSON
            documentoAnterior = creacion_json(
                ruta = Variables().help_directory,
                nombre = Variables().nombre_archivo_configuracion_filtros_reportes_autonomos,
                objeto = None
            ).comprobar_existencia

            # Nos aseguramos de que siempre sea una lista
            if not isinstance(documentoAnterior, list):
                documentoAnterior = []

            # 2. EVALUACIÓN DE LA LÓGICA
            
            # CASO 1: Si la lista está completamente vacía [] -> AGREGAR NORMALMENTE
            if len(documentoAnterior) == 0:
                primer_objeto = {
                    "id": "1",
                    "nombreReporte": nombre_reporte,
                    "fechaInicial": fechaInicial,
                    "fechaFinal": fechaFinal
                }
                creacion_json(
                    ruta = Variables().help_directory,
                    nombre = Variables().nombre_archivo_configuracion_filtros_reportes_autonomos,
                    objeto = primer_objeto
                ).agregar_json
                print("Lista vacía. Se agregó el primer registro.")
                
            # CASO 2: Si la lista ya contiene registros
            else:
                reporte_encontrado = False
                
                # Iteramos sobre la lista para buscar el reporte coincidente
                for registro in documentoAnterior:
                    if registro.get("nombreReporte") == nombre_reporte:
                        # 🎯 LOGICA DE ACTUALIZACIÓN DIRECTA USANDO TU MÉTODO:
                        id_registro = registro['id']
                        filtro_id = {"id": str(id_registro)}
                        
                        datos_actualizados = {
                            "id": str(id_registro),
                            "nombreReporte": nombre_reporte,
                            "fechaInicial": fechaInicial,
                            "fechaFinal": fechaFinal
                        }
                        
                        # Ejecutamos la actualización en el archivo pasando el filtro ID
                        creacion_json(
                            ruta = Variables().help_directory,
                            nombre = Variables().nombre_archivo_configuracion_filtros_reportes_autonomos,
                            objeto = filtro_id
                        ).actualizar_datos(datos_actualizados)
                        
                        reporte_encontrado = True
                        print(f"Se actualizaron los filtros en JSON para: {nombre_reporte}")
                        break
                
                # Si terminó de iterar y NO lo encontró -> LO AGREGA NORMALMENTE AL FINAL
                if not reporte_encontrado:
                    nuevo_id = str(len(documentoAnterior) + 1)
                    
                    nuevo_objeto = {
                        "id": nuevo_id,
                        "nombreReporte": nombre_reporte,
                        "fechaInicial": fechaInicial,
                        "fechaFinal": fechaFinal
                    }
                    creacion_json(
                        ruta = Variables().help_directory,
                        nombre = Variables().nombre_archivo_configuracion_filtros_reportes_autonomos,
                        objeto = nuevo_objeto
                    ).agregar_json
                    print(f"No existía el reporte. Se agregó {nombre_reporte} como nuevo registro.")

            # 3. Mensaje de Éxito y Cierre
            Mensajes_Alertas(
                "Filtros Actualizados",
                "Filtros Actualizados Correctamente.",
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
                f"Error al aplicar los cambios en el documento.\nDetalle: {e}",
                QMessageBox.Icon.Critical,
                None,
                botones=[
                    ("Aceptar", self.Aceptar_callback)
                ]
            ).mostrar

    def Aceptar_callback(self, clicked = False):
        pass
    
    def cargarConfiguracionFiltros(self, datos = None, reporte = None):
        if datos is None:
            datos = self.documento
            
        config_reporte = None
        if isinstance(datos, list):
            config_reporte = next((item for item in datos if item.get("nombreReporte") == reporte), None)
        elif isinstance(datos, dict):
            config_reporte = datos
            
        if not config_reporte:
            self.ui.fecha_fechaInicial.setDate(QDate.currentDate())
            self.ui.fecha_FechaFinal.setDate(QDate.currentDate())
            Mensajes_Alertas(
                "Sin Filtros Guardados",
                "No se encontraron filtros guardados para el reporte seleccionado.",
                QMessageBox.Icon.Information, 
                None,
                botones=[
                    ("Aceptar", self.Aceptar_callback)
                ]
            ).mostrar
            return
            
        str_fecha_ini = config_reporte.get('fechaInicial')
        str_fecha_fin = config_reporte.get('fechaFinal')
        
        # 🎯 CORRECCIÓN: Validamos que traiga texto y que no sea una cadena vacía
        if str_fecha_ini and str_fecha_ini.strip() != "":
            fecha_ini = QDate.fromString(str_fecha_ini, "dd-MM-yyyy")
            self.ui.fecha_fechaInicial.setDate(fecha_ini)
            self.ui.fecha_fechaInicial.show()
            if hasattr(self.ui, 'txt_fechaInicial'): self.ui.txt_fechaInicial.show()
        else:
            self.ui.fecha_fechaInicial.hide()
            if hasattr(self.ui, 'txt_fechaInicial'): self.ui.txt_fechaInicial.hide()

        if str_fecha_fin and str_fecha_fin.strip() != "":
            fecha_fin = QDate.fromString(str_fecha_fin, "dd-MM-yyyy")
            self.ui.fecha_FechaFinal.setDate(fecha_fin)
            self.ui.fecha_FechaFinal.show()
            if hasattr(self.ui, 'txt_fechaFinal'): self.ui.txt_fechaFinal.show()
        else:
            self.ui.fecha_FechaFinal.hide()
            if hasattr(self.ui, 'txt_fechaFinal'): self.ui.txt_fechaFinal.hide()

    def comprobacionArchivoConfiguracion(self):
        hoy = QDate.currentDate()
        nombreArchivo = Variables().nombre_archivo_configuracion_filtros_reportes_autonomos
        rutaDocumentoAyuda = Variables().help_directory
        objetoDocumento = {
            "nombreReporte": "",
            "fechaInicial": QDate(hoy.year(), hoy.month(), 1).toString("dd-MM-yyyy"),
            "fechaFinal": hoy.toString("dd-MM-yyyy")
        }
        documento = creacion_json(
            ruta = rutaDocumentoAyuda,
            nombre = nombreArchivo,
            objeto = objetoDocumento
        ).comprobar_existencia
        if documento:
            return documento, True
        return None, False
