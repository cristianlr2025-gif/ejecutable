import os
from cryptography.fernet import Fernet

class EncriptarPasswordController:
    def __init__(self, clave_secreta=None):
        # Fernet necesita una llave de 32 bytes en base64. 
        # Lo ideal es tenerla en tus variables de entorno (.env)
        # Si no existe, usamos una por defecto (¡Cambia esto en producción!)
        self.llave = clave_secreta or os.environ.get(
            "MI_LLAVE_SECRETA", 
            b'7_XW-V387GjY2X89FkRh_u_vX911M_ZzpY8vLm_o1Bs='
        )
        self.fernet = Fernet(self.llave)

    def encriptar_password(self, contraseña_plana: str) -> str:
        """Encripta la contraseña y la devuelve como STRING para el JSON"""
        # 1. Convertimos el string a bytes
        bytes_pass = contraseña_plana.encode('utf-8')
        # 2. Encriptamos (esto devuelve bytes)
        bytes_encriptados = self.fernet.encrypt(bytes_pass)
        # 3. .decode() transforma los bytes a un string seguro para el JSON
        return bytes_encriptados.decode('utf-8')

    def desencriptar_password(self, contraseña_encriptada_str: str) -> str:
        """Recibe el string del JSON y devuelve la contraseña original"""
        # 1. Convertimos el string del JSON de vuelta a bytes
        bytes_encriptados = contraseña_encriptada_str.encode('utf-8')
        # 2. Desencriptamos usando la llave
        bytes_desencriptados = self.fernet.decrypt(bytes_encriptados)
        # 3. Volvemos a hacerlo string legible
        return bytes_desencriptados.decode('utf-8')