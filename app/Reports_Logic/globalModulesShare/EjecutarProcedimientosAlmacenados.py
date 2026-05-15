from sqlalchemy import create_engine, text
import urllib
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
from datetime import datetime
import os

class EjecutorProcedimientos:
    def __init__(self, conexion):
        self.conexion = conexion
        self.errores = []
        self.exitosos = []
        self.log_file = "ejecucion_procedimientos.csv"
        self.carpeta_resultados = "resultados_procedimientos"
        
        if not os.path.exists(self.carpeta_resultados):
            os.makedirs(self.carpeta_resultados)
    
    def limpiar_para_excel(self, df):
        """Limpia caracteres no permitidos en Excel"""
        for col in df.select_dtypes(include=['object']).columns:
            df[col] = df[col].astype(str).apply(
                lambda x: ''.join(char for char in x if ord(char) >= 32 or char in '\n\r\t')
            )
        return df
    
    def ejecutar_un_procedimiento(self, nombre, query):
        try:
            df = self.conexion.ejecutar_procedimiento(query)
            
            # Verificar si tenemos datos válidos
            if df is not None and not df.empty:
                # Guardar en CSV
                nombre_archivo_csv = f"{self.carpeta_resultados}/{nombre}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
                df.to_csv(nombre_archivo_csv, index=False, encoding='utf-8-sig')
                
                # Intentar guardar en Excel
                try:
                    nombre_archivo_excel = f"{self.carpeta_resultados}/{nombre}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
                    df_limpio = self.limpiar_para_excel(df.copy())
                    df_limpio.to_excel(nombre_archivo_excel, index=False, engine='xlsxwriter')
                    archivo_msg = f"CSV y Excel"
                except Exception as excel_error:
                    archivo_msg = f"CSV (Error en Excel: {str(excel_error)[:50]})"
                
                self.exitosos.append({
                    'procedimiento': nombre,
                    'estado': 'EXITOSO',
                    'archivo': nombre_archivo_csv,
                    'filas': len(df),
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
                print(f"✅ [{nombre}] {len(df)} filas guardadas en {archivo_msg}")
                return True
            else:
                print(f"⚠️ [{nombre}] No retornó datos (DataFrame vacío o None)")
                self.errores.append({
                    'procedimiento': nombre,
                    'error': 'No retornó datos - El procedimiento puede requerir parámetros adicionales o no genera resultados',
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
                return False
                
        except Exception as e:
            error_msg = str(e)
            self.errores.append({
                'procedimiento': nombre,
                'error': error_msg,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
            print(f"❌ [{nombre}] Falló: {error_msg[:100]}")
            return False
    
    def ejecutar_en_serie(self, diccionario_procedimientos):
        print("\n" + "="*60)
        print("INICIANDO EJECUCIÓN EN SERIE")
        print("="*60)
        
        inicio_total = time.time()
        
        for nombre, query in diccionario_procedimientos.items():
            print(f"\n--- Procesando: {nombre} ---")
            self.ejecutar_un_procedimiento(nombre, query)
        
        fin_total = time.time()
        self.generar_reporte_final(fin_total - inicio_total, modo="SERIE")
    
    def ejecutar_en_paralelo(self, diccionario_procedimientos, max_workers=3):
        print("\n" + "="*60)
        print(f"INICIANDO EJECUCIÓN EN PARALELO (max_workers={max_workers})")
        print("="*60)
        
        inicio_total = time.time()
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_proc = {
                executor.submit(self.ejecutar_un_procedimiento, nombre, query): nombre 
                for nombre, query in diccionario_procedimientos.items()
            }
            
            for future in as_completed(future_to_proc):
                nombre = future_to_proc[future]
                try:
                    future.result()
                except Exception as e:
                    print(f"❌ [{nombre}] Error inesperado: {e}")
        
        fin_total = time.time()
        self.generar_reporte_final(fin_total - inicio_total, modo="PARALELO")
    
    def generar_reporte_final(self, tiempo_total, modo):
        print("\n" + "="*60)
        print("RESUMEN DE EJECUCIÓN")
        print("="*60)
        print(f"Modo: {modo}")
        print(f"Tiempo total: {tiempo_total:.2f} segundos")
        print(f"Procedimientos exitosos: {len(self.exitosos)}")
        print(f"Procedimientos fallidos: {len(self.errores)}")
        
        # Guardar log
        log_data = []
        for exito in self.exitosos:
            log_data.append({
                'procedimiento': exito['procedimiento'],
                'estado': 'EXITOSO',
                'archivo': exito['archivo'],
                'filas': exito['filas'],
                'error': '',
                'timestamp': exito['timestamp']
            })
        
        for error in self.errores:
            log_data.append({
                'procedimiento': error['procedimiento'],
                'estado': 'FALLIDO',
                'archivo': '',
                'filas': 0,
                'error': error['error'],
                'timestamp': error['timestamp']
            })
        
        if log_data:
            log_df = pd.DataFrame(log_data)
            log_df.to_csv(self.log_file, index=False, encoding='utf-8-sig')
            print(f"\n📋 Log guardado en: {self.log_file}")
        
        if self.errores:
            print("\n❌ PROCEDIMIENTOS QUE FALLARON:")
            for error in self.errores:
                print(f"  - {error['procedimiento']}: {error['error'][:100]}")
        
        if self.exitosos:
            print(f"\n✅ {len(self.exitosos)} procedimientos exitosos")
