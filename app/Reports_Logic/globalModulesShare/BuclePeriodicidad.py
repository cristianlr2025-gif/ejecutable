from datetime import datetime, timedelta
import time
from .ContenedorVariables import Variables
from .documentos_json import creacion_json

class BuclePeriodicidadController:
    def __init__(self, concesionario=None, rutaArchivo=None, nombreArchivo=None, ui=None):
        self.variables = Variables()
        self.concesionario = concesionario
        self.rutaArchivo = rutaArchivo
        self.nombreArchivo = nombreArchivo
        self.documento_completo = None  
        self.config_concesionario = None 
        self.ui = ui
        self.hilo_trabajador = None # Se asignará dinámicamente desde el QThread

    def comprobarDocumentoTiempos(self):
        try:
            self.documento_completo = creacion_json(self.rutaArchivo, self.nombreArchivo).comprobar_existencia
            if isinstance(self.documento_completo, list) and len(self.documento_completo) > 0:
                self.config_concesionario = next(
                    (item for item in self.documento_completo if item.get("concesionario") == self.concesionario), 
                    None
                )
                return True if self.config_concesionario else False
            return False
        except Exception as e:
            print(f"Error al comprobar el documento de tiempos: {e}")
            return False

    def iniciar_bucle_periodicidad(self):
        if not self.config_concesionario:
            print("No hay una configuración de concesionario cargada.")
            return

        str_inicio = self.config_concesionario['fechaInicio']
        str_fin = self.config_concesionario['fechaFin']
        horas = self.config_concesionario['periodoEjecucionHoras']
        minutos = self.config_concesionario['periodoEjecucionMinutos']
        
        print(f"--- Bucle de tiempo activo para: {self.concesionario} ---")
        intervalo_segundos = (horas * 3600) + (minutos * 60)
        
        dentro_del_rango = False
        proxima_ejecucion = None

        while True:
            ahora_dt = datetime.now()
            hora_actual = ahora_dt.time()
            
            hora_inicio = datetime.strptime(str_inicio, "%H:%M:%S").time()
            hora_fin = datetime.strptime(str_fin, "%H:%M:%S").time()
            
            if hora_inicio <= hora_actual <= hora_fin:
                
                # Caso A: Entrada inicial al horario programado
                if not dentro_del_rango:
                    print(f"[{ahora_dt.strftime('%H:%M:%S')}] -> Ventana horaria abierta. Primera ejecución automática en progreso...")
                    
                    if self.hilo_trabajador:
                        self.hilo_trabajador.ejecutar_procesamiento_reportes() # <--- LLAMADA DE EJECUCIÓN
                        
                    dentro_del_rango = True
                    proxima_ejecucion = ahora_dt + timedelta(seconds=intervalo_segundos)
                
                # Caso B: Evaluamos cumplimiento del período (Ej: pasó 1 hora o 1 minuto)
                elif ahora_dt >= proxima_ejecucion:
                    print(f"[{ahora_dt.strftime('%H:%M:%S')}] -> Ciclo cumplido. Re-ejecutando consultas automáticamente...")
                    
                    if self.hilo_trabajador:
                        self.hilo_trabajador.ejecutar_procesamiento_reportes() # <--- RE-EJECUCIÓN CÍCLICA
                        
                    proxima_ejecucion = ahora_dt + timedelta(seconds=intervalo_segundos)
            else:
                if dentro_del_rango:
                    print(f"[{ahora_dt.strftime('%H:%M:%S')}] -> Ventana de tiempo concluida para hoy.")
                    dentro_del_rango = False
                    proxima_ejecucion = None
            
            # Duerme 1 segundo para no estresar al procesador con el while True
            time.sleep(1)