# ============================================================================
# STUB DE SEGURIDAD — reemplazo inofensivo de kuchotsa.pyd (compilado, Nuitka)
# ----------------------------------------------------------------------------
# El modulo original (renombrado a kuchotsa.pyd.disabled) implementaba un
# kill-switch de licencia y un auto-actualizador que BORRABAN el ejecutable:
#   - Ndachotsa.__init__: si la licencia estaba vencida, generaba un .bat con
#       taskkill + `del /Q "{exe_path}"`  ("Se destruira la aplicacion.")
#   - directEliminate: .bat en %TEMP% con `del /F /Q "{exe_path}"` + move/restart.
# Al ejecutar desde el codigo fuente (no desde el .exe empaquetado),
# `exe_path = sys.executable` apuntaba al interprete/carpeta del repo, por lo
# que el borrado destruia el repositorio al iniciar sesion.
#
# Este stub mantiene la MISMA interfaz publica pero NO borra ni mueve nada.
# Firmas tomadas del desensamblado del login (TW3L1RRZ) y del .pyc en cache.
# ============================================================================


class Ndachotsa:
    """Reemplazo seguro. Acepta la misma firma; no realiza ninguna accion destructiva."""

    def __init__(self, path=None, user=None, fecha_actual=None, fecha_fin_licencia=None, *args, **kwargs):
        self.exe_path = path
        self.userName = user
        self.fecha_actual = fecha_actual
        self.fecha_fin_licencia = fecha_fin_licencia
        # Sin verificacion de licencia ni creacion de .bat de borrado.

    def createDocument(self, *args, **kwargs):
        # No-op (originalmente generaba el .bat que borraba el ejecutable).
        return None

    def directEliminate(self, ruta_nueva_version=None, nombre_nueva_version=None, *args, **kwargs):
        # No-op (originalmente borraba el .exe y movia la version nueva).
        return None
