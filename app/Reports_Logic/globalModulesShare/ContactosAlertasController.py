import os
import pywhatkit
import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6 import *
from ..ventanaspy.FormularioContactosAlertas import *
from .ContenedorVariables import Variables
from .documentos_json import creacion_json
from .mensajes_alertas import Mensajes_Alertas

class ContactosAlertasController(QDialog):
    def __init__(self):
        super(ContactosAlertasController, self).__init__()

        self.variables = Variables()
        self.ruta = self.variables.help_directory
        self.namejson = self.variables.nombreContactosAlertas
        
        # Leemos el estado inicial del JSON
        self.actualizar_referencia_json()

        self.ui = Ui_FormularioContactoUsuarios()
        self.ui.setupUi(self)
        self.setWindowTitle("Contactos de alertas")
        self.setWindowIcon(QIcon(":/Source/LOGO_KREI_3.ico"))
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Eventos de los botones de aceptar/cancelar
        self.ui.btn_btn_botonesContactoUsuarios.accepted.connect(self.guardar_contactos)
        self.ui.btn_btn_botonesContactoUsuarios.rejected.connect(self.close)
        
        # =======================================================================
        # 🔥 CONFIGURACIÓN DE LA TABLA Y SEÑALES
        # =======================================================================
        # Configuramos comportamiento básico de la tabla
        self.ui.tabla_contenidoUsuarios.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.ui.tabla_contenidoUsuarios.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.ui.tabla_contenidoUsuarios.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        
        # Conectamos el evento de clic en la tabla a nuestra función rellenadora
        self.ui.tabla_contenidoUsuarios.cellClicked.connect(self.seleccionar_contacto_tabla)
        
        # Cargamos los datos por primera vez en la interfaz gráfica
        self.cargar_tabla()

    def actualizar_referencia_json(self):
        """Vuelve a leer el archivo físico para asegurar datos sincronizados"""
        self.json = creacion_json(self.ruta, self.namejson).comprobar_existencia

    def cargar_tabla(self):
            """Limpia y rellena la tabla asegurando la estructura de las columnas"""
            self.actualizar_referencia_json()
            tabla = self.ui.tabla_contenidoUsuarios
            
            # 🚨 SOLUCIÓN 1: Forzar a la tabla a tener 3 columnas (Nombre, Correo, Teléfono)
            # Si la tabla no tiene columnas definidas en el .ui, no se mostrará nada.
            tabla.setColumnCount(3)
            tabla.setHorizontalHeaderLabels(["Nombre", "Correo", "Teléfono"])
            
            # Limpiamos filas anteriores
            tabla.setRowCount(0) 
            
            # Depuración en consola para ver qué está leyendo realmente tu sistema
            print(f"DEBUG - Datos leídos del JSON: {self.json} (Tipo: {type(self.json)})")
            
            if not self.json:
                print("⚠️ El JSON está vacío o no se pudo leer.")
                return

            # Si por alguna razón tu clase 'creacion_json' devuelve una lista dentro de otra o un elemento único
            if isinstance(self.json, dict):
                lista_contactos = [self.json]
            elif isinstance(self.json, list):
                lista_contactos = self.json
            else:
                print("❌ Error: El formato de self.json no es una lista válida para iterar.")
                return

            # Recorremos la lista de contactos
            for fila_idx, contacto in enumerate(lista_contactos):
                tabla.insertRow(fila_idx)
                
                # Extraemos los campos exactos de tu JSON
                nombre = str(contacto.get("nombreUsuario", ""))
                correo = str(contacto.get("correoUsuario", ""))
                numero = str(contacto.get("numeroUsuario", ""))
                
                # Creamos los QTableWidgetItem
                item_nombre = QTableWidgetItem(nombre)
                item_correo = QTableWidgetItem(correo)
                item_numero = QTableWidgetItem(numero)
                
                # Guardamos el objeto completo (incluyendo tu ID dinámico "gdQeFApR0zvJMNw")
                item_nombre.setData(Qt.ItemDataRole.UserRole, contacto)
                
                # Insertamos físicamente en las celdas
                tabla.setItem(fila_idx, 0, item_nombre)
                tabla.setItem(fila_idx, 1, item_correo)
                tabla.setItem(fila_idx, 2, item_numero)
                
            # Ajustamos el tamaño visual
            tabla.resizeColumnsToContents()
            tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            print(f" Se listaron {len(lista_contactos)} registros en la tabla.")

    def seleccionar_contacto_tabla(self, row, column):
        """Se ejecuta cuando el usuario hace clic en una celda de la tabla"""
        # Obtenemos el primer ítem de la fila seleccionada (la columna 0 contiene el UserRole)
        item_principal = self.ui.tabla_contenidoUsuarios.item(row, 0)
        
        if item_principal:
            # Extraemos el diccionario original que guardamos previamente
            contacto_datos = item_principal.data(Qt.ItemDataRole.UserRole)
            
            if contacto_datos and isinstance(contacto_datos, dict):
                # Volcamos los valores directamente en tus cajas de texto de la UI
                self.ui.cajatxt_nombreUsuario.setText(contacto_datos.get("nombreUsuario", ""))
                self.ui.cajatxt_correoUsuario.setText(contacto_datos.get("correoUsuario", ""))
                self.ui.cajatxt_numeroUsuario.setText(contacto_datos.get("numeroUsuario", ""))
                
                # Opcional: Activar el radio button si fuera necesario identificar que está en modo edición
                if hasattr(self.ui, 'rb_agregarContactoUsuario'):
                    self.ui.rb_agregarContactoUsuario.setChecked(True)

    def guardar_contactos(self):
        nombre = self.ui.cajatxt_nombreUsuario.text().strip()
        correo = self.ui.cajatxt_correoUsuario.text().strip()
        numero = self.ui.cajatxt_numeroUsuario.text().strip()
        
        if not nombre or not correo or not numero:
            QMessageBox.warning(self, "Campos incompletos", "Por favor, complete todos los campos.")
            return
            
        nuevo_contacto = {
            "nombreUsuario": nombre,
            "correoUsuario": correo,
            "numeroUsuario": numero
        }
        
        if len(self.json) == 0:
            creacion_json(
                ruta = Variables().help_directory,
                nombre = Variables().nombreContactosAlertas,
                objeto = nuevo_contacto
            ).agregar_json  
            print(f"Lista vacía. Se agregó el primer contacto: {nombre}")
        if self.ui.rb_agregarContactoUsuario.isChecked():
            usuarioEncontrado = False
            
            for registro in self.json:
                if registro.get("nombreUsuario") == nombre:
                    id_registro = registro['id']
                    filtro_id = {"id": str(id_registro)}
                    
                    datos_actualizados = {
                        "id": str(id_registro),
                        "nombreUsuario": nombre,
                        "correoUsuario": correo,
                        "numeroUsuario": numero
                    }
                    
                    creacion_json(
                        ruta = Variables().help_directory,
                        nombre = Variables().nombreContactosAlertas,
                        objeto = filtro_id
                    ).actualizar_datos(datos_actualizados)
                    
                    usuarioEncontrado = True
                    print(f"Se actualizaron los datos en JSON para: {nombre}")
                    break
            
            if not usuarioEncontrado:
                nuevo_id = str(len(self.json) + 1)
                nuevo_objeto = {
                    "id": nuevo_id,
                    "nombreUsuario": nombre,
                    "correoUsuario": correo,
                    "numeroUsuario": numero
                }
                creacion_json(
                    ruta = Variables().help_directory,
                    nombre = Variables().nombreContactosAlertas,
                    objeto = nuevo_objeto
                ).agregar_json
                print(f"No existía el usuario. Se agregó {nombre} como nuevo registro.")
            Mensajes_Alertas(
                "Contacto guardado",
                "El contacto se ha guardado correctamente.",
                QMessageBox.Icon.Information, 
                None,
                botones=[
                    ("Aceptar", self.Aceptar_callback)
                ]
            ).mostrar
        elif self.ui.rb_eliminarContactoUsuario.isChecked():
            self.eliminar_contacto()
            
        self.cargar_tabla()
        
        # Limpiamos los campos para dejar el formulario listo para otra captura
        self.ui.cajatxt_nombreUsuario.clear()
        self.ui.cajatxt_correoUsuario.clear()
        self.ui.cajatxt_numeroUsuario.clear()

    def eliminar_contacto(self):
        if self.ui.rb_eliminarContactoUsuario.isChecked():
            nombre = self.ui.cajatxt_nombreUsuario.text().strip()
            
            if not nombre:
                QMessageBox.warning(self, "Campo vacío", "Por favor, ingrese el nombre del contacto a eliminar.")
                return
            
            contacto_encontrado = False
            
            for registro in self.json:
                if registro.get("nombreUsuario") == nombre:
                    id_registro = registro['id']
                    filtro_id = {"id": str(id_registro)}
                    
                    creacion_json(
                        ruta = Variables().help_directory,
                        nombre = Variables().nombreContactosAlertas,
                        objeto = filtro_id
                    ).eliminar_datos_json
                    
                    contacto_encontrado = True
                    print(f"Se eliminó el contacto: {nombre}")
                    break
            
            if not contacto_encontrado:
                QMessageBox.information(self, "Contacto no encontrado", f"No se encontró un contacto con el nombre '{nombre}'.")
                return
            
            # 🔥 RE-CARGAMOS LA TABLA: Refresca el QTableWidget para mostrar los cambios inmediatamente
            self.cargar_tabla()
            
            # Limpiamos los campos para dejar el formulario listo para otra captura
            self.ui.cajatxt_nombreUsuario.clear()
            self.ui.cajatxt_correoUsuario.clear()
            self.ui.cajatxt_numeroUsuario.clear()
            return
        QMessageBox.information(self, "Contacto no encontrado", f"No se encontró un contacto con el nombre '{nombre}'.")
        
    def Aceptar_callback(self):
        pass
    
class EnvioAlertaController:

    def __init__(self, mensaje=None):
        self.mensaje = mensaje
        self.variables = Variables()
        self.ruta = self.variables.help_directory
        self.namejson = self.variables.nombreContactosAlertas

        # Configuración de SMTP
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.sender_email = "neal.ocaffry@gmail.com"
        self.sender_password = "pgmp qpid njvn biwg"

        print(f"Mensaje recibido en EnvioAlertaController: {self.mensaje}")

    def obtener_contactos(self):
        """Obtiene la lista de contactos desde el archivo JSON de alertas"""
        try:
            json_data = creacion_json(
                self.ruta, self.namejson
            ).comprobar_existencia

            if isinstance(json_data, dict):
                return [json_data]
            elif isinstance(json_data, list):
                return json_data
            else:
                print("❌ Error: Formato de JSON no válido")
                return []
        except Exception as e:
            print(f"❌ Error al obtener contactos: {str(e)}")
            return []

    def enviar_alerta_correo(self):
        """Envía una alerta por correo electrónico a todos los contactos que tengan correo registrado"""
        if not self.mensaje:
            print("⚠️ No hay mensaje para enviar")
            return False

        contactos = self.obtener_contactos()
        if not contactos:
            print("⚠️ No hay contactos registrados para enviar alertas")
            return False

        correos_exitosos = 0
        correos_fallidos = 0
        errores = []

        for contacto in contactos:
            nombre_contacto = contacto.get("nombreUsuario", "Sin nombre")
            correo_destino = contacto.get("correoUsuario", "").strip()

            # Validación interna de existencia de correo
            if not correo_destino:
                print(
                    f"⚠️ Contacto '{nombre_contacto}' saltado: No tiene correo registrado"
                )
                continue

            try:
                mensaje_correo = MIMEMultipart("alternative")
                mensaje_correo["Subject"] = (
                    "🚨 Alerta de Sistema - ProyectoKWESTE"
                )
                mensaje_correo["From"] = self.sender_email
                mensaje_correo["To"] = correo_destino

                timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                body_html = f"""
                <html>
                    <body style="font-family: Arial, sans-serif; background-color: #f4f4f4;">
                        <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
                            <h2 style="color: #d32f2f; border-bottom: 2px solid #d32f2f; padding-bottom: 10px;">
                                🚨 ALERTA DEL SISTEMA
                            </h2>
                            <p style="color: #333; font-size: 14px;">
                                <strong>Estimado {nombre_contacto},</strong>
                            </p>
                            <p style="color: #555; font-size: 14px; line-height: 1.6;">
                                {self.mensaje}
                            </p>
                            <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                            <p style="color: #999; font-size: 12px;">
                                <strong>Información del envío:</strong><br>
                                Fecha y hora: {timestamp}<br>
                                Sistema: ProyectoKWESTE - RMPG
                            </p>
                        </div>
                    </body>
                </html>
                """

                body_text = f"""
                ALERTA DEL SISTEMA
                
                Estimado {nombre_contacto},
                
                {self.mensaje}
                
                Información del envío:
                Fecha y hora: {timestamp}
                Sistema: ProyectoKWESTE - RMPG
                """

                mensaje_correo.attach(MIMEText(body_text, "plain", "utf-8"))
                mensaje_correo.attach(MIMEText(body_html, "html", "utf-8"))

                with smtplib.SMTP(self.smtp_server, self.smtp_port) as servidor:
                    servidor.starttls()
                    servidor.login(self.sender_email, self.sender_password)
                    servidor.send_message(mensaje_correo)

                print(
                    f"✅ Correo enviado exitosamente a {nombre_contacto} ({correo_destino})"
                )
                correos_exitosos += 1

            except smtplib.SMTPAuthenticationError:
                print(
                    "❌ Error de autenticación SMTP - Verifica las credenciales"
                )
                errores.append("Error de autenticación en servidor SMTP")
                break
            except Exception as e:
                print(
                    f"❌ Error al enviar correo a {nombre_contacto}: {str(e)}"
                )
                correos_fallidos += 1
                errores.append(f"'{nombre_contacto}': {str(e)}")

        # Resumen del envío de correos
        print("\n" + "=" * 60)
        print("📧 RESUMEN DEL ENVÍO DE ALERTAS POR CORREO")
        print("=" * 60)
        print(f"✅ Correos enviados exitosamente: {correos_exitosos}")
        print(f"❌ Correos fallidos en el proceso: {correos_fallidos}")
        print("=" * 60)

        return correos_exitosos > 0

    def enviar_alerta_whatsapp_simple(self):
        """Envía una alerta por WhatsApp a través del webhook de n8n a todos los contactos que tengan un número registrado, sin requerir parámetros."""
        if not self.mensaje:
            print("⚠️ No hay mensaje para enviar")
            return False

        contactos = self.obtener_contactos()
        if not contactos:
            print("⚠️ No hay contactos registrados para enviar alertas")
            return False

        whatsapps_exitosos = 0
        whatsapps_saltados = 0

        webhook_url = "https://n8n.kenworthdafdeleste.com/webhook/alerta"

        for contacto in contactos:
            nombre_contacto = contacto.get("nombreUsuario", "Sin nombre")
            # Extrae el número de teléfono directamente desde la estructura del JSON
            numero_telefono = contacto.get("numeroUsuario", "")

            if not numero_telefono:
                print(
                    f"⚠️ Contacto '{nombre_contacto}' saltado: No tiene número de WhatsApp registrado"
                )
                whatsapps_saltados += 1
                continue

            try:
                # Limpiar el número de espacios y caracteres especiales
                numero_telefono = (
                    str(numero_telefono)
                    .strip()
                    .replace(" ", "")
                    .replace("-", "")
                    .replace("(", "")
                    .replace(")", "")
                )

                # Formatear código de país si no empieza con '+'
                if not numero_telefono.startswith("+"):
                    numero_formateado = f"{numero_telefono}"
                else:
                    numero_formateado = numero_telefono

                timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

                payload = {
                    "numero": numero_formateado,
                    "mensaje": self.mensaje,
                    "timestamp": timestamp,
                    "sistema": "ProyectoKWESTE - RMPG",
                }

                print(
                    f"📱 Enviando WhatsApp a {nombre_contacto} ({numero_formateado})..."
                )

                response = requests.post(webhook_url, json=payload, timeout=10)

                if response.status_code == 200:
                    print(f"✅ Mensaje enviado exitosamente a {nombre_contacto}")
                    whatsapps_exitosos += 1
                else:
                    print(
                        f"❌ Error en el servidor n8n para {nombre_contacto}: {response.status_code}"
                    )

            except requests.exceptions.RequestException as e:
                print(
                    f"❌ Error de red/conexión al enviar WhatsApp a {nombre_contacto}: {str(e)}"
                )
            except Exception as e:
                print(
                    f"❌ Error inesperado con el contacto {nombre_contacto}: {str(e)}"
                )

        print("\n" + "=" * 60)
        print("📱 RESUMEN DEL ENVÍO DE ALERTAS POR WHATSAPP")
        print("=" * 60)
        print(f"✅ Mensajes enviados con éxito: {whatsapps_exitosos}")
        print(f"⚠️ Contactos sin número (saltados): {whatsapps_saltados}")
        print("=" * 60)

        return whatsapps_exitosos > 0