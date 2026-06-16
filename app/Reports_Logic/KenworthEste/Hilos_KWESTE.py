import os
import shutil
import traceback
import concurrent.futures
from PyQt6.QtCore import QThread, pyqtSignal
from ..globalModulesShare.ContactosAlertasController import ContactosAlertasController, EnvioAlertaController
from ..globalModulesShare.ContenedorVariables import Variables
from ..globalModulesShare.documentos_json import creacion_json
from .KenworthConnect import KenworthConnect

class Hilos_KWESTE(QThread):
    signal = pyqtSignal()
    signalDocumentosErroneos = pyqtSignal(str, str)
    signalShowTrabajos = pyqtSignal()
    signalShowProcesados = pyqtSignal()
    signalNombreArchivo = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.variables = Variables()

    def run(self):
        array_errores = []
        detalle_error = None
        kwe = KenworthConnect()
        
        # Diccionario de mapeo de nomenclaturas y métodos de procesamiento
        diccionario_archivos = {
            "CE.xlsx" : kwe.Credito,
            "ICE.xlsx" : kwe.Inventario,
            "BOE.xlsx" : kwe.BackOrders,
            "SVE.xlsx" : kwe.SalidasEnVale,
            "SCE.xlsx" : kwe.SeguimientoCores,
            "OSE.xlsx" : kwe.OrdenesDeServicio,
            "TEE.xlsx" : kwe.TrabajosPorEstado,
            "PCE.xlsx" : kwe.PagoClientes,
            "CDE.xlsx" : kwe.Compras,
            "IUE.xlsx" : kwe.InventarioUnidades,
            "SDE.xlsx" : kwe.ServicioDetallado,
            "SDET.xlsx": kwe.ServicioDetalladoTecnicos,
            "TTF.xlsx" : kwe.TrabajosPorTecnicosFact,
            "RE.xlsx" : kwe.Refacciones,
            "RFE.xlsx" : kwe.ResultadosFinancieros,
            "VPMATRIZ.xls" : kwe.VentasPerdidasMatriz,
            "VPTREBOL.xls" : kwe.VentasPerdidasTrebol,
            "VPVERACRUZ.xls" : kwe.VentasPerdidasVeracruz,
            "VPORIZABA.xls" : kwe.VentasPerdidasOrizaba,
            "VPTEHUACAN.xls" : kwe.VentasPerdidasTehuacan,
            "VPVILLAHERMOSA.xls" : kwe.VentasPerdidasVillahermosa,
            "VPCOATZACOALCOS.xls" : kwe.VentasPerdidasCoatzacoalcos,
            "VPMERIDA.xls" : kwe.VentasPerdidasMerida,
            "VPTUXTLA1.xls" : kwe.VentasPerdidasTuxtla1,
            "VPOAXACA.xls" : kwe.VentasPerdidasOaxaca,
            "VPTUXTLA2.xls" : kwe.VentasPerdidasTuxtla2,
            "NCP.xlsx": kwe.NotaCreditoProveedor,
            "RIE.xlsx": kwe.ReporteInventarioConnect
        }
        
        while True:
            carpeta_de_trabajos = os.listdir(self.variables.ruta_Trabajos_kwe)
            if not carpeta_de_trabajos:
                nombre_documento = ""
                self.signalNombreArchivo.emit(nombre_documento)
                return
            else:
                for nombre_archivo in carpeta_de_trabajos:
                    if nombre_archivo in diccionario_archivos:
                        try:
                            self.signalNombreArchivo.emit(nombre_archivo)
                            Metodo = diccionario_archivos[nombre_archivo]
                            Metodo(nombre_archivo=nombre_archivo, df=None)
                            self.Comprobacion_Originales(nombre_archivo)
                            self.signalShowTrabajos.emit()
                            self.signalShowProcesados.emit()
                        except Exception as e:
                            array_errores.append(nombre_archivo)
                            detalle_error = traceback.format_exc()
                            self.Comprobacion_Errores(nombre_archivo)
                            self.signalShowTrabajos.emit()
                            self.signalShowProcesados.emit()
                            continue
                    else:
                        nombre_archivo_error = nombre_archivo
                        array_errores.append(nombre_archivo_error)
                        self.Comprobacion_Errores(nombre_archivo)
                        self.signalShowTrabajos.emit()
                        self.signalShowProcesados.emit()
                        continue
                self.signalShowTrabajos.emit()
                self.signalShowProcesados.emit()
                
            if array_errores:
                mensaje = ""
                x = 1
                for i in array_errores:
                    mensaje += f'{x}.-{i}\n'
                    x += 1
                if detalle_error is not None:
                    self.signalDocumentosErroneos.emit(mensaje, detalle_error)
                else:
                    self.signalDocumentosErroneos.emit(mensaje, None)
                continue
            self.signalShowTrabajos.emit()
            self.signalShowProcesados.emit()

    def Comprobacion_Originales(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_original_kwe, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_original_kwe)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_original_kwe)

    def Comprobacion_Errores(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_errores_kwe, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_errores_kwe)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_errores_kwe)
            
            
            
class EjecucionAutomaticaDBThread(QThread):
    """
    Hilo autónomo encargado de la descarga y procesamiento periódico de reportes 
    desde la base de datos de SQL Server utilizando un Pool de hilos interno (ThreadPoolExecutor).
    """
    signal = pyqtSignal()
    signalDocumentosErroneos = pyqtSignal(str, str)
    signalShowTrabajos = pyqtSignal()
    signalShowProcesados = pyqtSignal()
    signalNombreArchivo = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.reportesProcesados = []
        self.variables = Variables()
        self.conn = None
        self.cursor = None
        self.rutaDocumentoFiltros = Variables().help_directory
        self.nombreDocumentoFiltros = Variables().nombre_archivo_configuracion_filtros_reportes_autonomos
        self.datasets = {}
        self.controlador = None
        
    def set_controlador(self, controlador_bucle):
        """Recibe la instancia configurada del controlador de periodicidad"""
        self.controlador = controlador_bucle

    def comprobarDocumentoFiltros(self):
        """Valida la existencia y el contenido del archivo JSON de filtros"""
        documento = creacion_json(self.rutaDocumentoFiltros, self.nombreDocumentoFiltros, None).comprobar_existencia
        if documento and isinstance(documento, list) and len(documento) > 0:
            return documento, True
        return None, False
        
    def set_connection(self, conn, cursor):
        """Inyección de dependencia para compartir conexiones si es necesario"""
        self.conn = conn
        self.cursor = cursor
        if self.conn is not None and self.cursor is not None:
            print("Conexión recibida correctamente en el hilo de EjecucionAutomaticaDB")
        else:
            print("No se recibió una conexión válida en el hilo de EjecucionAutomaticaDB")

    def ejecutar_procesamiento_reportes(self):
        """
        Orquesta toda la lógica pesada de negocio de extracción SQL. 
        Esta función es invocada por el Bucle de periodicidad de forma externa.
        """
        print("-> [HILO] Iniciando descarga y procesamiento de reportes programados...")
        
        # Reseteamos estados de la ejecución anterior para evitar acumulación
        self.reportesProcesados = []
        self.datasets = {}
        
        lista_documentos, estado = self.comprobarDocumentoFiltros()
        kwe = KenworthConnect()
        
        if not estado:
            print("Archivo de configuración de filtros vacío o no encontrado.")
            alerta = EnvioAlertaController(mensaje="⚠️ Alerta de Sistema: Archivo de configuración de filtros vacío o no encontrado.")
            alerta.enviar_alerta_correo()
            alerta.enviar_alerta_whatsapp_simple()
            return
        
        # 1. Estructura Base: Guardamos las plantillas de Query
        estructuraBaseReportes = {
            'FacturaVentasRefacciones': {
                'nombre_archivo': 'RE.xlsx',
                'nombreReporte': 'FACTURAS DE VENTAS DE REFACCIONES',
                'funcion': kwe.Refacciones,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[ReportesSPVentasDetallado]
                    @TiposDoctos = NULL, @IncluyeCores = 1, @AfectarUtilidad = 0, @Departamentos = '1',
                    @ArticulosCat = NULL, @Articulos = NULL, @SeriesFacturas = NULL, @SeriesNotasCredito = NULL,
                    @Sucursales = NULL, @IdCliente = NULL, @Vendedores = NULL,
                    @FechaDoctoRangoIni = '{fecha_ini_sql}', @FechaDoctoRangoFin = '{fecha_fin_sql}',
                    @FormatoQuery = 1, @RegresarComoQuery = 0, @Unidades = 0, @FormaPago = NULL, @IdMoneda = NULL,
                    @IdArticuloClasTipo = NULL, @IdTipoGrupo = NULL, @SoloCteFlotDep = 0, @ConverteoFiltra = 'C',
                    @IncluirCostosContabilidad = 0, @ConsultaReporteInventario = 1, @Tabla = NULL, @Tabla2 = NULL,
                    @SaleForceService = 0, @SalesI = 0, @IndicadorETL = 0, @IntercambiarCtePxCteS = 0,
                    @IdUsuarioActual = 11604, @IdSucursalActual = 21, @IdsGruposClientes = NULL, @RegresarFiltrosGenerales = 0
                """
            },
            'VentaServicioDetallado': {
                'nombre_archivo': 'SDE.xlsx',
                'nombreReporte': 'VENTAS DE SERVICIO DETALLADO',
                'funcion': kwe.ServicioDetallado,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[VentasServicioSA]
                    @IdCliente='', @IdSucursal='', @FechaInicial='{fecha_ini_sql}', @FechaFinal='{fecha_fin_sql}',
                    @Cores=0, @VentaInterna=1, @TipoConsulta=1, @Articulo='', @FormaPago=NULL, @IdMoneda=1,
                    @IdArea='', @TipoServicio='', @IncluirNC=1, @TablaTemp='', @MonedaSeleccionada=0,
                    @IncluirMovtosConta=0, @IncluirTrabajoTec=0, @IncluirTrabFact=0, @VIIgualDepto=1,
                    @IdUsuarioActual=NULL, @IdSucursalActual=NULL, @IncluirCitas=0, @VIIgualDeptoDifSuc=0
                """
            },
            'VencimientoClientesCredito': {
                'nombre_archivo': 'CE.xlsx',
                'nombreReporte': 'VENCIMIENTO CLIENTES (CREDITO)',
                'funcion': kwe.Credito,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[ClientesVencimientos]
                    @Clientes = NULL, @Actual = 0, @Fecha = '{fecha_fin_sql}', @IdMoneda = 0, @IdVendedor = NULL,
                    @IdSucursal = NULL, @Cores = NULL, @Col1 = 30, @Col2 = 60, @Col3 = 90, @DiasVencido = 0,
                    @SaldoaFavor = 1, @TipoReporte = 0, @Departamento = '1, 2, 5', @InsertarCIC = 0,
                    @SaldosFavorFContado = 0, @TipoDoctos = '2, 6', @IncluirGrupo = 0, @Grupos = NULL,
                    @IdComprobacion = NULL, @EnviarReporte = 0, @IdSucursalResponsable = NULL,
                    @IncluirRequisContado = 0, @RegresarFiltros = 0, @TablaIndidcadores = 0, @TablConciliacion = NULL,
                    @FormaPago = '', @SoloDF = 0, @SaleForceService = 0
                """
            },
            'VencimientoClientesSalidasVale': {
                'nombre_archivo': 'SVE.xlsx',
                'nombreReporte': 'VENCIMIENTO CLIENTES (SALIDAS EN VALE)',
                'funcion': kwe.SalidasEnVale,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[ClientesVencimientos]
                    @Clientes = NULL, @Actual = 0, @Fecha = '{fecha_fin_sql}', @IdMoneda = 0, @IdVendedor = NULL,
                    @IdSucursal = NULL, @Cores = NULL, @Col1 = 30, @Col2 = 60, @Col3 = 90, @DiasVencido = 0,
                    @SaldoaFavor = 1, @TipoReporte = 0, @Departamento = '1, 2, 5', @InsertarCIC = 0,
                    @SaldosFavorFContado = 0, @TipoDoctos = '8', @IncluirGrupo = 0, @Grupos = NULL,
                    @IdComprobacion = NULL, @EnviarReporte = 0, @IdSucursalResponsable = NULL,
                    @IncluirRequisContado = 0, @RegresarFiltros = 0, @TablaIndidcadores = 0, @TablConciliacion = NULL,
                    @FormaPago = '', @SoloDF = 0, @SaleForceService = 0
                """
            },
            'ReporteComprasDetallado': {
                'nombre_archivo': 'CDE.xlsx',
                'nombreReporte': 'REPORTE DE COMPRAS DETALLADO',
                'funcion': kwe.Compras,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC ReportesSP.ReportesSPComprasDetallado
                    @TiposDoctos='2', @TiposInventarios=null, @IncluyeCores=1, @Departamentos='1',
                    @ArticulosCat=null, @Articulos=null, @Sucursales=null, @Proveedores=null,
                    @TipoFecha='0', @FechaIni='{fecha_ini_sql}', @FechaFin='{fecha_fin_sql}',
                    @Moneda=1, @NotasCargo=0, @MonedaSeleccionada=0, @SaleForceService=0
                """
            },
            'Unidades': {
                'nombre_archivo': 'IUE.xlsx',
                'nombreReporte': 'INVENTARIO DE UNIDADES',
                'funcion': kwe.InventarioUnidades,
                'query_template': """
                    SET NOCOUNT ON;
                    EXEC [ReportesSP].[ReporteUnidades]
                    @TipoUnidad='1', @EstadoUnidad='', @TipoInventario='2,27', @Modelo='', @Condicion='1,2',
                    @Costos=0, @ParaInv=1, @IdVendedores=null, @Deptos='3, 4, 27', @EsNotificacion=0,
                    @EsRevaluacion=0, @FechaRevaluacion=null, @RegresaQuery=Null, @IdUsuarioActual=null,
                    @IdSucursalActual=null, @IncluirVentas=1, @FechaDoctoRangoIni='{fecha_ini_sql}',
                    @FechaDoctoRangoFin='{fecha_fin_sql}', @IdMoneda=1, @Sucursales=null, @EsIndicadores=0
                """
            },
        }

        # 2. Match de fechas dinámico contra el JSON de filtros
        diccionarioProcedimientosDB = {}
        for llave, info in estructuraBaseReportes.items():
            config_json = next((item for item in lista_documentos if item.get("nombreReporte", "").upper() == info['nombreReporte'].upper()), None)
            
            if config_json and config_json.get("fechaInicial") and config_json.get("fechaFinal"):
                di, mi, ai = config_json["fechaInicial"].split("-")
                df, mf, af = config_json["fechaFinal"].split("-")
                
                query_listo = info['query_template'].format(
                    fecha_ini_sql=f"{ai}-{mi}-{di}", 
                    fecha_fin_sql=f"{af}-{mf}-{df}"
                )
                
                diccionarioProcedimientosDB[llave] = {
                    'nombre_archivo': info['nombre_archivo'],
                    'nombreReporte': info['nombreReporte'],
                    'query': query_listo,
                    'funcion': info['funcion']
                }

        if not diccionarioProcedimientosDB:
            print("No se encontraron reportes emparejados con filtros válidos.")
            alerta = EnvioAlertaController(mensaje="⚠️ No se encontraron reportes emparejados con filtros válidos en el archivo de configuración.")
            alerta.enviar_alerta_correo()
            alerta.enviar_alerta_whatsapp_simple()
            return

        errores, detalle_errores = [], []
        
        # 3. Función interna de procesamiento por hilo en el Pool
        def ejecutar_procedimiento(nombreProc, info):
            nombre_archivo = info['nombre_archivo']
            nombre_reporte_legible = info['nombreReporte']
            queryProc = info['query']
            funcion = info['funcion']
            try:
                self.signalNombreArchivo.emit(nombre_archivo)
                
                # Intentar conexión a Base de Datos
                try:
                    conn, cursor = ConexionDB().conectarDB()
                    if conn is None: 
                        raise Exception("Error de conexión: El método conectarDB() devolvió None.")
                except Exception as db_err:
                    raise Exception(f"Falla crítica de Conexión a Base de Datos -> {str(db_err)}")
                
                # Intentar lectura de Query
                try:
                    df = pd.read_sql(queryProc, conn)
                    conn.commit()
                except Exception as sql_err:
                    raise Exception(f"Falla al ejecutar Query SQL -> {str(sql_err)}")
                
                # Intentar procesamiento del reporte y guardado
                try:
                    funcion(nombre_archivo, df)
                    self.Comprobacion_Originales(nombre_archivo)
                except Exception as func_err:
                    raise Exception(f"Falla en el desarrollo/guardado del reporte -> {str(func_err)}")
                
                return nombreProc, nombre_reporte_legible, df, None
                
            except Exception as e:
                self.Comprobacion_Errores(nombre_archivo)
                return nombreProc, nombre_reporte_legible, None, str(e)
            finally:
                self.signalShowTrabajos.emit()
                self.signalShowProcesados.emit()
                if 'cursor' in locals() and cursor:
                    try: cursor.close()
                    except: pass
                if 'conn' in locals() and conn:
                    try: conn.close()
                    except: pass

        # 4. Pool multi-hilos ejecutor (Límite de 3 workers)
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
            futuros = {executor.submit(ejecutar_procedimiento, k, v): k for k, v in diccionarioProcedimientosDB.items()}
            for futuro in concurrent.futures.as_completed(futuros):
                nombreProc, nombre_reporte_legible, df, error = futuro.result()
                if error:
                    errores.append(nombre_reporte_legible)
                    detalle_errores.append(f"❌ {nombre_reporte_legible}: {error}")
                else:
                    self.datasets[nombreProc] = df
                    self.reportesProcesados.append(nombre_reporte_legible)
        
        # 5. Construcción de reporte consolidado para notificaciones
        lineas_mensaje = [
            "RESUMEN DE EJECUCIÓN AUTÓNOMA DE REPORTES\n",
            "✅ REPORTES PROCESADOS CON ÉXITO:"
        ]
        if self.reportesProcesados:
            for rep in self.reportesProcesados:
                lineas_mensaje.append(f"  • {rep}")
        else:
            lineas_mensaje.append("  • Ninguno")
            
        lineas_mensaje.append("\n❌ REPORTES CON ERRORES / NO PROCESADOS:")
        if detalle_errores:
            for detr in detalle_errores:
                lineas_mensaje.append(f"  • {detr}")
        else:
            lineas_mensaje.append("  • Ninguno (¡Todo se procesó correctamente!)")
            
        mensaje_completo_correo = "\n".join(lineas_mensaje)
        
        # Consola de debug
        print("\n" + "="*50)
        print(mensaje_completo_correo)
        print("="*50 + "\n")
        
        # Enviar las alertas unificadas
        alerta = EnvioAlertaController(mensaje=mensaje_completo_correo)
        alerta.enviar_alerta_correo()
        alerta.enviar_alerta_whatsapp_simple()
        
        self.signalNombreArchivo.emit("")
        
        if errores:
            mensaje_interfaz = "".join(f"{x}.- {i}\n" for x, i in enumerate(errores, 1))
            self.signalDocumentosErroneos.emit(mensaje_interfaz, "\n".join(detalle_errores))

    def run(self):
        """
        Punto de entrada nativo de QThread.
        Inyecta la referencia de este hilo al controlador de periodicidad para arrancar el bucle.
        """
        print("Iniciando infraestructura de ejecución automática en segundo plano...")
        if self.controlador:
            self.controlador.hilo_trabajador = self
            self.controlador.iniciar_bucle_periodicidad()
        else:
            print("Error fatal: El hilo inició sin un controlador de tiempos asignado.")

    def Comprobacion_Originales(self, file_name):
        """Mueve los archivos generados con éxito a la carpeta de Originales"""
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_original_kwe, file_name)
        if os.path.exists(ruta_origen):
            if os.path.exists(destino_archivoOriginal): 
                os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_original_kwe)

    def Comprobacion_Errores(self, file_name):
        """Mueve los archivos con fallas a la carpeta de Errores"""
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_errores_kwe, file_name)
        if os.path.exists(ruta_origen):
            if os.path.exists(destino_archivoOriginal): 
                os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_errores_kwe)
            
            
class Hilo_Contabilidad(QThread):
    signal = pyqtSignal()
    signalDocumentosErroneos = pyqtSignal(str, str)
    signalShowTrabajos = pyqtSignal()
    signalShowProcesados = pyqtSignal()
    signalNombreArchivo = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.variables = Variables()

    def run(self):
        kwe = KenworthConnect()
        mensaje_detalle_error = None
        array_errores = []
        diccionario_archivos = {
            "BCC.xlsx" : kwe.BalanzaComprobacionCierre,
            "BCCM.xlsx" : kwe.BalanzaComprobacionMensual,
            "FFC.xlsx" : kwe.FondoFijoCajaCierre,
            "FFCM.xlsx" : kwe.FondoFijoCajaMensual,
            "DGC.xlsx": kwe.DepositosGarantiaCierre,
            "DGCM.xlsx": kwe.DepositosGarantiaMensual,
            "APC.xlsx": kwe.AnticipoProveedorCierre,
            "APCM.xlsx": kwe.AnticipoProveedorMensual,
            "CCC.xlsx" : kwe.CarteraClientesCierre,
            "CCCM.xlsx" : kwe.CarteraClientesMensual,
            "BES.xlsx" : kwe.balanza_saldos_kweste1004,
            "BVSCP.xlsx" : kwe.balanza_saldos_kweste2001,
            "CES.xlsx" : kwe.cartera_saldos_kweste1004,
            "CVSBP.xlsx" : kwe.cartera_saldos_kweste2001,
            "BESM.xlsx" : kwe.balanza_saldos_kweste_mes1004,
            "BVSCPM.xlsx" : kwe.balanza_saldos_kweste_mes2001,
            "CESM.xlsx" : kwe.cartera_saldos_kweste_mes1004,
            "CVSBPM.xlsx" : kwe.cartera_saldos_kweste_mes2001,
            "FPC.xlsx" : kwe.FacturaProveedorContabilidad,
            "CYFC.xlsx" : kwe.CYFcierre_mensual,
            "CYFCM.xlsx" : kwe.CYFinter_mensual,
            "BCCC.xlsx" : kwe.BalanzaCompletaCierre,
            "BCCCM.xlsx" : kwe.BalanzaCompletaMensual,
            "AMCS.xlsx" : kwe.AnexoMovimientoComparativoServicio,
            "AMCSM.xlsx" : kwe.AnexoMovimientoComparativoServicioMensual,
            "SMK.xlsx" : kwe.ServicioMensualKenmex,
            "SMKM.xlsx" : kwe.ServicioMensualKenmexMensual,
            "CIR.xlsx": kwe.Ventas,
            "IUC.xlsx": kwe.InventarioUnidadesContabilidadCierre,
            "IUCM.xlsx" : kwe.InventarioUnidadesContabilidadMensual,
            "ICC.xlsx" : kwe.InventarioCosteadoContabilidadCierre,
            "ICCM.xlsx" : kwe.InventarioCosteadoContabilidadMenusal,
            "OSC.xlsx": kwe.OrdenesDeServicioContabilidad,
            "VSCM.xlsx": kwe.VentaDeServicioContabilidadMensual,
            "VSC.xlsx": kwe.VentaDeServicioContabilidadCierre,
            "CFDIS.xls": kwe.CFDIsContabilidadCierre,
            "CFDISM.xls": kwe.CFDIsContabilidadMensual,
            "CDEFS.xlsx" : kwe.ComprasDetalladoFactSitic,
            "NCPDFS.xlsx" : kwe.NotasCargoProveedor,
            "NCRFS.xlsx" : kwe.NcrFactSitic,
            "FFS.xlsx" : kwe.FacturasFactSat,
            "NCFS.xlsx" : kwe.NotaCreditoFactSat,
        }
        while True:
            carpeta_de_trabajos = os.listdir(self.variables.ruta_Trabajos_kwe)
            if not carpeta_de_trabajos:
                nombre_documento = ""
                self.signalNombreArchivo.emit(nombre_documento)
                return
            else:
                for nombre_archivo in carpeta_de_trabajos:
                    if (nombre_archivo in diccionario_archivos):
                        try:
                            self.signalNombreArchivo.emit(nombre_archivo)
                            Metodo = diccionario_archivos[nombre_archivo]
                            Metodo(nombre_archivo = nombre_archivo, df=None)
                            self.Comprobacion_Originales(nombre_archivo)
                            self.signalShowTrabajos.emit()
                            self.signalShowProcesados.emit()
                        except Exception as e:
                            array_errores.append(nombre_archivo)
                            mensaje_detalle_error = traceback.format_exc()
                            self.Comprobacion_Errores(nombre_archivo)
                            self.signalShowTrabajos.emit()
                            self.signalShowProcesados.emit()
                            continue
                    else:
                        nombre_archivo_error = nombre_archivo
                        array_errores.append(nombre_archivo_error)
                        self.Comprobacion_Errores(nombre_archivo)
                        self.signalShowTrabajos.emit()
                        self.signalShowProcesados.emit()
                        continue
                self.signalShowTrabajos.emit()
                self.signalShowProcesados.emit()
            if array_errores:
                mensaje = ""
                x = 1
                for i in array_errores:
                    mensaje += f'{x}.-{i}\n'
                    x += 1
                if mensaje_detalle_error is not None:
                    self.signalDocumentosErroneos.emit(mensaje, mensaje_detalle_error)
                else:
                    self.signalDocumentosErroneos.emit(mensaje, None)
                continue
            self.signalShowTrabajos.emit()
            self.signalShowProcesados.emit()

    def Comprobacion_Originales(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_original_kwe, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_original_kwe)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_original_kwe)

    def Comprobacion_Errores(self, file_name):
        ruta_origen = os.path.join(self.variables.ruta_Trabajos_kwe, file_name)
        destino_archivoOriginal = os.path.join(self.variables.ruta_errores_kwe, file_name)
        if not os.path.exists(destino_archivoOriginal):
            shutil.move(ruta_origen, self.variables.ruta_errores_kwe)
        else:
            os.remove(destino_archivoOriginal)
            shutil.move(ruta_origen, self.variables.ruta_errores_kwe)