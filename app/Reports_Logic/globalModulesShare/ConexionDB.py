import sys
import pyodbc
from PyQt6 import *
from PyQt6.QtWidgets import *
from ..ventanaspy.UI_CONEXIONDB import Ui_Form
from .documentos_json import creacion_json
from .ContenedorVariables import Variables
from .mensajes_alertas import Mensajes_Alertas
from .Encript import *

class ConexionDB(QWidget):
    def __init__(self):
        super(ConexionDB, self).__init__()
        self.windowCredencialesDB = Ui_Form()
        self.windowCredencialesDB.setupUi(self)
        self.json = None
        self.ComprobarExistenciaJsonCredencialesDB()
        self.controladorEncript = EncriptarPasswordController()
        self.windowCredencialesDB.btn_btn_aceptarCredencialesDB.clicked.connect(self.SaveJsonCredencialesDB)

    def ComprobarExistenciaJsonCredencialesDB(self):
        self.variables = Variables()
        self.ruta = self.variables.help_directory
        self.namejson = self.variables.credenciales_db_file
        self.json = creacion_json(self.ruta, self.namejson, {"usuario" : "", "password" : "", "servidor" : "", "base_datos" : ""}).comprobar_existencia
        if self.json:
            for campo in self.json:
                self.windowCredencialesDB.txt_usuarioDB.setText(campo["usuario"])
                self.windowCredencialesDB.txt_passwordDB.setText(campo["password"])
                self.windowCredencialesDB.txt_hostDB.setText(campo["servidor"])
                self.windowCredencialesDB.txt_portDB.setText(campo["puerto"])
                self.windowCredencialesDB.txt_nombreDB.setText(campo["base_datos"])

    def SaveJsonCredencialesDB(self):
        self.variables = Variables()
        self.usuario = self.windowCredencialesDB.txt_usuarioDB.text().strip()
        self.contraNormal = self.windowCredencialesDB.txt_passwordDB.text().strip()
        self.password = self.controladorEncript.encriptar_password(self.contraNormal)
        self.host = self.windowCredencialesDB.txt_hostDB.text().strip()
        self.puerto = self.windowCredencialesDB.txt_portDB.text().strip()
        self.nombre_db = self.windowCredencialesDB.txt_nombreDB.text().strip()
        self.ruta = self.variables.help_directory
        self.namejson = self.variables.credenciales_db_file
        self.json = creacion_json(
            self.ruta, 
            self.namejson, 
            {
                "usuario" : self.usuario, 
                "password" : self.password, 
                "servidor" : self.host, 
                "puerto" : self.puerto, 
                "base_datos" : self.nombre_db
            }
            ).agregar_json_unico_dato
        
    def conectarDB(self):
        self.variables = Variables()
        self.ruta = self.variables.help_directory
        self.namejson = self.variables.credenciales_db_file
        self.json = creacion_json(self.ruta, self.namejson, {"usuario" : "", "password" : "", "servidor" : "", "base_datos" : ""}).comprobar_existencia
        self.conn = None
        self.cursor = None
        if self.json:
            for campo in self.json:
                try:
                    # SQL Server connection string using pyodbc
                    # Note: We use 'ODBC Driver 17 for SQL Server' as default.
                    # The port is appended to the server with a comma if it exists.
                    server = campo["servidor"]
                    if "puerto" in campo and campo["puerto"]:
                        server = f"{server},{campo['puerto']}"
                        
                    conn_str = (
                        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
                        f"SERVER={server};"
                        f"DATABASE={campo['base_datos']};"
                        f"UID={campo['usuario']};"
                        f"PWD={self.controladorEncript.desencriptar_password(campo['password'])};"
                        "TrustServerCertificate=yes;"
                    )
                    
                    self.conn = pyodbc.connect(conn_str)
                    self.cursor = self.conn.cursor()
                except Exception as e:
                    print(f"Error al conectar con SQL Server: {e}")
                    self.conn = None
                    self.cursor = None
        return self.conn, self.cursor
    
    def desconectarDB(self):
        self.cursor.close()
        self.conn.close()
