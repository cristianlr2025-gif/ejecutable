# ============================================================================
# REEMPLAZO de R9T2FG5Y.pyd (validacion de login) — SIN caducidad de licencia
# ----------------------------------------------------------------------------
# Mantiene la validacion de usuario/contraseña contra la misma Google Sheet,
# pero ELIMINA el bloqueo por fecha de licencia: si las credenciales son
# correctas, el acceso siempre queda "disponible".
#
# Interfaz esperada por el login (TW3L1RRZ.ingresar):
#   respuesta = verificar_acceso(user, password)   # -> dict
#   usa: respuesta['estado'] (True/False), respuesta['disponible'] (True/False),
#        respuesta['mensaje'], respuesta['fecha_actual'],
#        respuesta['fecha_fin_licencia'], respuesta['usuario']
#   - estado True + disponible True  -> entra (PrincipalWindow(usuarioInfo=respuesta))
#   - estado True + disponible False -> llama excepsion() (licencia)  [neutralizado]
#   - estado False/None              -> muestra respuesta['mensaje']
# ============================================================================
import csv
from datetime import datetime, date

import requests

URL_CSV = 'https://docs.google.com/spreadsheets/d/1MaBvEeh8FX585CO9FlImGJSpxs6PwNzlb-EQSdNbYNk/export?format=csv'

# Fecha lejana: el login nunca la tratara como vencida.
_SIN_CADUCIDAD = date(2099, 12, 31)


def _resp(estado, mensaje, fecha_actual, fecha_fin=None, usuario=None):
    return {
        'estado': estado,
        'mensaje': mensaje,
        'disponible': True,
        'fecha_actual': fecha_actual,
        'fecha_fin_licencia': fecha_fin,
        'usuario': usuario,
    }


def verificar_acceso(usuario_ingresado, password_ingresada):
    fecha_actual = datetime.now().date()
    try:
        response = requests.get(URL_CSV, timeout=20)
        response.raise_for_status()
        response.encoding = 'utf-8-sig'
        lector = csv.reader(response.text.splitlines())
        next(lector, None)  # saltar encabezado: User | Password | licencia | departamento
        for fila in lector:
            if len(fila) < 2:
                continue
            user_excel = fila[0]
            pass_excel = fila[1]
            departament = fila[3] if len(fila) > 3 else ''
            if user_excel == usuario_ingresado and pass_excel == password_ingresada:
                # Credenciales correctas: acceso concedido SIN verificar caducidad.
                return _resp(
                    True,
                    'Usuario logueado exitosamente',
                    fecha_actual,
                    fecha_fin=_SIN_CADUCIDAD,
                    usuario={'usuario': user_excel, 'departamento': departament},
                )
        return _resp(False, 'Usuario o contraseña incorrectos.', fecha_actual)
    except requests.exceptions.RequestException as e:
        return _resp(False, f'No hay conexion a internet para validar el acceso.\n({e})', fecha_actual)
    except Exception as e:
        return _resp(False, f'Error inesperado al validar el acceso: {e}', fecha_actual)
