# ============================================================================
# STUB DE SEGURIDAD — reemplazo inofensivo de VersionCheck.pyd (Nuitka)
# ----------------------------------------------------------------------------
# El modulo original (renombrado a VersionCheck.pyd.disabled) consultaba
# GitHub (LAngelVp/ProccessKWESTE) y, si la version difería, descargaba la
# nueva y llamaba a kuchotsa.Ndachotsa.directEliminate(), que BORRABA el
# ejecutable y la carpeta (destruyendo el repo al correr desde fuente).
#
# Este stub mantiene la interfaz que usa el login (TW3L1RRZ):
#   - VersionCheckController(path)
#   - .verificar_json_al_inicio()
#   - .obtenerVersionRemota()   -> True  (= "version al dia", NO actualiza)
# De este modo el login nunca dispara descarga/auto-update ni borrado.
# ============================================================================


class VersionCheckController:
    """Reemplazo seguro: reporta siempre que la version esta al dia."""

    def __init__(self, path=None, *args, **kwargs):
        self.rutaEjecutable = path

    def verificar_json_al_inicio(self, *args, **kwargs):
        # No-op (originalmente construia/validaba el JSON de version).
        return None

    def obtenerVersionRemota(self, *args, **kwargs):
        # True => el login (comprobateVersion) lo interpreta como "al dia"
        # y NO ejecuta ninguna actualizacion ni reinicio.
        return True
