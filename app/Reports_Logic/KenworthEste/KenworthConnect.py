# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
from .Logica_Reportes.Credito import *
from .Logica_Reportes.Inventario import *
from .Logica_Reportes.BackOrders import * 
from .Logica_Reportes.SalidasEnVale import *
from .Logica_Reportes.SeguimientoCores import *
from .Logica_Reportes.OrdenesDeServicio import *
from .Logica_Reportes.TrabajosPorEstado import *
from .Logica_Reportes.PagoClientes import *
from .Logica_Reportes.Compras import *
from .Logica_Reportes.InventarioUnidades import *
from .Logica_Reportes.ServicioDetallado import *
from .Logica_Reportes.Refacciones import *
from .Logica_Reportes.Financiero import *
from .Logica_Reportes.VentasPerdidas import *
from .Logica_Reportes.SaldosBalanzaCartera import *
from .Logica_Reportes.TrabajoPorTecnicos import *
from .Logica_Reportes.ContabilidadBalanzaComprobacion import *
from .Logica_Reportes.AnexosYMovimientosContabilidad import *
from .Logica_Reportes.Contabilidad import *
from .Logica_Reportes.ContabilidadCarteraClientes import *
from .Logica_Reportes.Contabilidad_FacturaProveedoresFormaPago import *
from .Logica_Reportes.Contabilidad_CYF import *
from .Logica_Reportes.BalanzaComprobacionCompleta import *
from .Logica_Reportes.Inventario import *
from .Logica_Reportes.Refacciones import *
from .Logica_Reportes.NotaCreditoProveedor import *
from .Logica_Reportes.ReporteInventario import *

class KenworthConnect():
    def __init__(self):
        pass
        self.saldosCarteraBalanza = SaldosBalanzaCarteraController()
        self.trabajosTecnicosServicioDetallado  = TrabajosPorTecnicosController()
    def cartera_saldos_kweste1004(self, nombre_archivo = None, df = None):
        self.saldosCarteraBalanza.cartera(self, nombre_archivo = None, df = None)
    def cartera_saldos_kweste2001(self, nombre_archivo = None, df = None):
        self.saldosCarteraBalanza.cartera2001(self, nombre_archivo = None, df = None)
    def balanza_saldos_kweste1004(self, nombre_archivo = None, df = None):
        self.saldosCarteraBalanza.balanza(self, nombre_archivo = None, df = None)
    def balanza_saldos_kweste2001(self, nombre_archivo = None, df = None):
        self.saldosCarteraBalanza.balanza2001(self, nombre_archivo = None, df = None)
    def cartera_saldos_kweste_mes1004(self, nombre_archivo = None, df = None):
        self.saldosCarteraBalanza.cartera_mes(self, nombre_archivo = None, df = None)
    def cartera_saldos_kweste_mes2001(self, nombre_archivo = None, df = None):
        self.saldosCarteraBalanza.cartera_mes2001(self, nombre_archivo = None, df = None)
    def balanza_saldos_kweste_mes1004(self, nombre_archivo = None, df = None):
        self.saldosCarteraBalanza.balanza_mes(self, nombre_archivo = None, df = None)
    def balanza_saldos_kweste_mes2001(self, nombre_archivo = None, df = None):
        self.saldosCarteraBalanza.balanza_mes2001(self, nombre_archivo = None, df = None)
    def Credito(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        Credito(nombre_archivo = nombre, df = data)
    def Inventario(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        Inventario(nombre_archivo = nombre, df = data)
        
    def BackOrders(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        BackOrders(nombre_archivo = nombre, df = data)
        
    def SalidasEnVale(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        SalidasEnVale(nombre_archivo = nombre, df = data)
        
    def SeguimientoCores(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        SeguimientoCores(nombre_archivo = nombre, df = data)
        
    def OrdenesDeServicio(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        OrdenesDeServicio().ordenesServicioKWESTE(nombre_archivo = nombre, df = data)
        
    def TrabajosPorEstado(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        TrabajosPorEstado(nombre_archivo = nombre, df = data)
        
    def PagoClientes(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        PagoClientes(nombre_archivo = nombre, df = data)
        
    def Compras(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        Compras(nombre_archivo = nombre, df = data)
        
    def InventarioUnidades(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        InventarioUnidades().inventarioKWESTE(nombre_archivo = nombre, df = data)
        
    def ServicioDetallado(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        ServicioDetallado().obtenerDocumentoServicioDetallado(nombre_archivo = nombre, df = data)
        
    def ServicioDetalladoTecnicos(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        self.trabajosTecnicosServicioDetallado.ejecutarServicioDetallado(nombre_archivo = nombre, df = data)
        
    def TrabajosPorTecnicosFact(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        self.trabajosTecnicosServicioDetallado.ejecutarTrabajosPorTecnico(nombre_archivo = nombre, df = data)
        
    def Refacciones(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        Refacciones(nombre, data)
        
    def ResultadosFinancieros(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        ResultadosFinancieros(nombre_archivo = nombre, df = data)
        
    def ComprasDetalladoFactSitic(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        FactSitic_document().compras_detallado(nombre_archivo = nombre, df = data)
        
    def NotasCargoProveedor(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        FactSitic_document().notas_cargo_proveedor(nombre_archivo = nombre, df = data)
        
    def NcrFactSitic(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        Nota_credito_retenido().Ncr(nombre_archivo = nombre, df = data)
        
    def FacturasFactSat(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        FactSat_document().Facturas(nombre_archivo = nombre, df = data)
        
    def NotaCreditoFactSat(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        FactSat_document().Nota_de_credito(nombre_archivo = nombre, df = data)
        
    def VentasPerdidasMatriz(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        VentasPerdidas().venta_perdida_matriz(nombre_archivo = nombre, df = data)
        
    def VentasPerdidasTrebol(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        VentasPerdidas().venta_perdida_trebol(nombre_archivo = nombre, df = data)
        
    def VentasPerdidasVeracruz(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        VentasPerdidas().venta_perdida_veracruz(nombre_archivo = nombre, df = data)
        
    def VentasPerdidasOrizaba(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        VentasPerdidas().venta_perdida_orizaba(nombre_archivo = nombre, df = data)
        
    def VentasPerdidasTehuacan(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_tehuacan(nombre_archivo = nombre_archivo, df = df)
        
    def VentasPerdidasVillahermosa(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_villahermosa(nombre_archivo = nombre_archivo, df = df)
        
    def VentasPerdidasCoatzacoalcos(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_coatzacoalcos(nombre_archivo = nombre_archivo, df = df)
        
    def VentasPerdidasMerida(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_merida(nombre_archivo = nombre_archivo, df = df)
        
    def VentasPerdidasOaxaca(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_oaxaca(nombre_archivo = nombre_archivo, df = df)
        
    def VentasPerdidasTuxtla1(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_tuxtla1(nombre_archivo = nombre_archivo, df = df)
        
    def VentasPerdidasTuxtla2(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_tuxtla2(nombre_archivo = nombre_archivo, df = df)
        
    def Ventas(self, nombre_archivo = None, df = None):
        Ventas(self, nombre_archivo = nombre_archivo, df = df)
        
    def BalanzaComprobacionCierre(self, nombre_archivo = None, df = None):
        ContabilidadBalanzaComprobacionAnalisis().balanza_comprobacion_cierre(nombre_archivo = nombre_archivo, df = df)
        
    def BalanzaComprobacionMensual(self, nombre_archivo = None, df = None):
        ContabilidadBalanzaComprobacionAnalisis().balanza_comprobacion_Mensual(nombre_archivo = nombre_archivo, df = df)
        
    def FondoFijoCajaCierre(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().caja_chica_funcion_cierre(nombre_archivo = nombre_archivo, df = df)
        
    def FondoFijoCajaMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().caja_chica_funcion_mensual(nombre_archivo = nombre_archivo, df = df)
        
    def CarteraClientesCierre(self, nombre_archivo = None, df = None):
        CarteraClientesContabilidad().cartera_clientes_cierre(nombre_archivo = nombre_archivo, df = df)
        
    def CarteraClientesMensual(self, nombre_archivo = None, df = None):
        CarteraClientesContabilidad().cartera_clientes_mensual(nombre_archivo = nombre_archivo, df = df)
        
    def DepositosGarantiaCierre(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().depositos_garantia_funcion_cierre(nombre_archivo = nombre_archivo, df = df)
        
    def DepositosGarantiaMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().depositos_garantia_funcion_mensual(nombre_archivo = nombre_archivo, df = df)
        
    def AnticipoProveedorCierre(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().anticipo_proveedores_funcion_cierre(nombre_archivo = nombre_archivo, df = df)
        
    def AnticipoProveedorMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().anticipo_proveedores_funcion_mensual(nombre_archivo = nombre_archivo, df = df)
        
    def AnexoMovimientoComparativoServicio(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().anexos_movimientos_comparativo_servicio(nombre_archivo = nombre_archivo, df = df)
        
    def AnexoMovimientoComparativoServicioMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().anexos_movimientos_comparativo_servicio_mensual(nombre_archivo = nombre_archivo, df = df)
        
    def ServicioMensualKenmex(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().servicio_kenmex(nombre_archivo = nombre_archivo, df = df)
        
    def ServicioMensualKenmexMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().servicio_kenmex_mensual(nombre_archivo = nombre_archivo, df = df)
        
    def FacturaProveedorContabilidad(self, nombre_archivo = None, df = None):
        FacturaProveedoresFormaPago(nombre_archivo = nombre_archivo, df = df)
        
    def CYFinter_mensual(self, nombre_archivo = None, df = None):
        CYFCAnalisis().reporte_cyf_mensual(nombre_archivo = nombre_archivo, df = df)
        
    def CYFcierre_mensual(self, nombre_archivo = None, df = None):
        CYFCAnalisis().reporte_cyf_final(nombre_archivo = nombre_archivo, df = df)
        
    def BalanzaCompletaMensual(self, nombre_archivo = None, df = None):
        BalanzaCompleta().balanza_completa_mensual(nombre_archivo = nombre_archivo, df = df)
        
    def BalanzaCompletaCierre(self, nombre_archivo = None, df = None):
        BalanzaCompleta().balanza_completa_cierre(nombre_archivo = nombre_archivo, df = df)
        
    def InventarioUnidadesContabilidadMensual(self, nombre_archivo = None, df = None):
        InventarioUnidades().inventarioContabilidadMensual(nombre_archivo = nombre_archivo, df = df)
        
    def InventarioUnidadesContabilidadCierre(self, nombre_archivo = None, df = None):
        InventarioUnidades().inventarioContabilidadCierre(nombre_archivo = nombre_archivo, df = df)
        
    def InventarioCosteadoContabilidadCierre(self, nombre_archivo = None, df = None):
        InventarioContabilidad().nomenclaturaInventarioCierre(nombre_archivo = nombre_archivo, df = df)
        
    def InventarioCosteadoContabilidadMenusal(self, nombre_archivo = None, df = None):
        InventarioContabilidad().nomenclaturaInventarioMes(nombre_archivo = nombre_archivo, df = df)
        
    def OrdenesDeServicioContabilidad(self, nombre_archivo = None, df = None):
        OrdenesDeServicio().ordenesServicioKWESTEContabilidad(nombre_archivo = nombre_archivo, df = df)
        
    def VentaDeServicioContabilidadMensual(self, nombre_archivo = None, df = None):
        VentasServicio().reporteVentasServicioMensual(nombre_archivo = nombre_archivo, df = df)
        
    def VentaDeServicioContabilidadCierre(self, nombre_archivo = None, df = None):
        VentasServicio().reporteVentasServicioCierre(nombre_archivo = nombre_archivo, df = df)
        
    def CFDIsContabilidadMensual(self, nombre_archivo = None, df = None):
        CFDIs().reporteCFDsMensual(nombre_archivo = nombre_archivo, df = df)
        
    def CFDIsContabilidadCierre(self, nombre_archivo = None, df = None):
        CFDIs().reporteCFDsCierre(nombre_archivo = nombre_archivo, df = df)
        
    def NotaCreditoProveedor(self, nombre_archivo = None, df = None):
        NotaCreditoProveedor(nombre_archivo = nombre_archivo, df = df)
        
    def ReporteInventarioConnect(self, nombre_archivo = None, df = None):
        ReporteInventarioClass(nombre_archivo=nombre_archivo, df=df)
        
    