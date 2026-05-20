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
        Credito(self, nombre_archivo = None, df = None)
    def Inventario(self, nombre_archivo = None, df = None):
        Inventario(self, nombre_archivo = None, df = None)
    def BackOrders(self, nombre_archivo = None, df = None):
        BackOrders(self, nombre_archivo = None, df = None)
    def SalidasEnVale(self, nombre_archivo = None, df = None):
        SalidasEnVale(self, nombre_archivo = None, df = None)
    def SeguimientoCores(self, nombre_archivo = None, df = None):
        SeguimientoCores(self, nombre_archivo = None, df = None)
    def OrdenesDeServicio(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        OrdenesDeServicio().ordenesServicioKWESTE(self, nombre_archivo = nombre, df = data)
    def TrabajosPorEstado(self, nombre_archivo = None, df = None):
        TrabajosPorEstado(self, nombre_archivo = None, df = None)
    def PagoClientes(self, nombre_archivo = None, df = None):
        PagoClientes(self, nombre_archivo = None, df = None)
    def Compras(self, nombre_archivo = None, df = None):
        Compras(self, nombre_archivo = None, df = None)
    def InventarioUnidades(self, nombre_archivo = None, df = None):
        InventarioUnidades().inventarioKWESTE(self, nombre_archivo = None, df = None)
    def ServicioDetallado(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        ServicioDetallado().obtenerDocumentoServicioDetallado(nombre_archivo = nombre, df = data)
    def ServicioDetalladoTecnicos(self, nombre_archivo = None, df = None):
        self.trabajosTecnicosServicioDetallado.ejecutarServicioDetallado(self, nombre_archivo = None, df = None)
    def TrabajosPorTecnicosFact(self, nombre_archivo = None, df = None):
        self.trabajosTecnicosServicioDetallado.ejecutarTrabajosPorTecnico(self, nombre_archivo = None, df = None)
    def Refacciones(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        Refacciones(nombre, data)
    def ResultadosFinancieros(self, nombre_archivo = None, df = None):
        ResultadosFinancieros(self, nombre_archivo = None, df = None)
    def ComprasDetalladoFactSitic(self, nombre_archivo = None, df = None):
        FactSitic_document().compras_detallado(self, nombre_archivo = None, df = None)
    def NotasCargoProveedor(self, nombre_archivo = None, df = None):
        FactSitic_document().notas_cargo_proveedor(self, nombre_archivo = None, df = None)
    def NcrFactSitic(self, nombre_archivo = None, df = None):
        Nota_credito_retenido().Ncr(self, nombre_archivo = None, df = None)
    def FacturasFactSat(self, nombre_archivo = None, df = None):
        FactSat_document().Facturas(self, nombre_archivo = None, df = None)
    def NotaCreditoFactSat(self, nombre_archivo = None, df = None):
        FactSat_document().Nota_de_credito(self, nombre_archivo = None, df = None)
    def VentasPerdidasMatriz(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_matriz(self, nombre_archivo = None, df = None)
    def VentasPerdidasTrebol(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_trebol(self, nombre_archivo = None, df = None)
    def VentasPerdidasVeracruz(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_veracruz(self, nombre_archivo = None, df = None)
    def VentasPerdidasOrizaba(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_orizaba(self, nombre_archivo = None, df = None)
    def VentasPerdidasTehuacan(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_tehuacan(self, nombre_archivo = None, df = None)
    def VentasPerdidasVillahermosa(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_villahermosa(self, nombre_archivo = None, df = None)
    def VentasPerdidasCoatzacoalcos(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_coatzacoalcos(self, nombre_archivo = None, df = None)
    def VentasPerdidasMerida(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_merida(self, nombre_archivo = None, df = None)
    def VentasPerdidasOaxaca(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_oaxaca(self, nombre_archivo = None, df = None)
    def VentasPerdidasTuxtla1(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_tuxtla1(self, nombre_archivo = None, df = None)
    def VentasPerdidasTuxtla2(self, nombre_archivo = None, df = None):
        VentasPerdidas().venta_perdida_tuxtla2(self, nombre_archivo = None, df = None)
    def Ventas(self, nombre_archivo = None, df = None):
        Ventas(self, nombre_archivo = None, df = None)
    def BalanzaComprobacionCierre(self, nombre_archivo = None, df = None):
        ContabilidadBalanzaComprobacionAnalisis().balanza_comprobacion_cierre(self, nombre_archivo = None, df = None)
    def BalanzaComprobacionMensual(self, nombre_archivo = None, df = None):
        ContabilidadBalanzaComprobacionAnalisis().balanza_comprobacion_Mensual(self, nombre_archivo = None, df = None)
    def FondoFijoCajaCierre(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().caja_chica_funcion_cierre(self, nombre_archivo = None, df = None)
    def FondoFijoCajaMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().caja_chica_funcion_mensual(self, nombre_archivo = None, df = None)
    def CarteraClientesCierre(self, nombre_archivo = None, df = None):
        CarteraClientesContabilidad().cartera_clientes_cierre(self, nombre_archivo = None, df = None)
    def CarteraClientesMensual(self, nombre_archivo = None, df = None):
        CarteraClientesContabilidad().cartera_clientes_mensual(self, nombre_archivo = None, df = None)
    def DepositosGarantiaCierre(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().depositos_garantia_funcion_cierre(self, nombre_archivo = None, df = None)
    def DepositosGarantiaMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().depositos_garantia_funcion_mensual(self, nombre_archivo = None, df = None)
    def AnticipoProveedorCierre(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().anticipo_proveedores_funcion_cierre(self, nombre_archivo = None, df = None)
    def AnticipoProveedorMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().anticipo_proveedores_funcion_mensual(self, nombre_archivo = None, df = None)
    def AnexoMovimientoComparativoServicio(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().anexos_movimientos_comparativo_servicio(self, nombre_archivo = None, df = None)
    def AnexoMovimientoComparativoServicioMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().anexos_movimientos_comparativo_servicio_mensual(self, nombre_archivo = None, df = None)
    def ServicioMensualKenmex(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().servicio_kenmex(self, nombre_archivo = None, df = None)
    def ServicioMensualKenmexMensual(self, nombre_archivo = None, df = None):
        AnexosYMovimientosContabilidadAnalisis().servicio_kenmex_mensual(self, nombre_archivo = None, df = None)
    def FacturaProveedorContabilidad(self, nombre_archivo = None, df = None):
        FacturaProveedoresFormaPago(self, nombre_archivo = None, df = None)
    def CYFinter_mensual(self, nombre_archivo = None, df = None):
        CYFCAnalisis().reporte_cyf_mensual(self, nombre_archivo = None, df = None)
    def CYFcierre_mensual(self, nombre_archivo = None, df = None):
        CYFCAnalisis().reporte_cyf_final(self, nombre_archivo = None, df = None)
    def BalanzaCompletaMensual(self, nombre_archivo = None, df = None):
        BalanzaCompleta().balanza_completa_mensual(self, nombre_archivo = None, df = None)
    def BalanzaCompletaCierre(self, nombre_archivo = None, df = None):
        BalanzaCompleta().balanza_completa_cierre(self, nombre_archivo = None, df = None)
    def InventarioUnidadesContabilidadMensual(self, nombre_archivo = None, df = None):
        InventarioUnidades().inventarioContabilidadMensual(self, nombre_archivo = None, df = None)
    def InventarioUnidadesContabilidadCierre(self, nombre_archivo = None, df = None):
        InventarioUnidades().inventarioContabilidadCierre(self, nombre_archivo = None, df = None)
    def InventarioCosteadoContabilidadCierre(self, nombre_archivo = None, df = None):
        InventarioContabilidad().nomenclaturaInventarioCierre(self, nombre_archivo = None, df = None)
    def InventarioCosteadoContabilidadMenusal(self, nombre_archivo = None, df = None):
        InventarioContabilidad().nomenclaturaInventarioMes(self, nombre_archivo = None, df = None)
    def OrdenesDeServicioContabilidad(self, nombre_archivo = None, df = None):
        OrdenesDeServicio().ordenesServicioKWESTEContabilidad(self, nombre_archivo = None, df = None)
    def VentaDeServicioContabilidadMensual(self, nombre_archivo = None, df = None):
        VentasServicio().reporteVentasServicioMensual(self, nombre_archivo = None, df = None)
    def VentaDeServicioContabilidadCierre(self, nombre_archivo = None, df = None):
        VentasServicio().reporteVentasServicioCierre(self, nombre_archivo = None, df = None)
    def CFDIsContabilidadMensual(self, nombre_archivo = None, df = None):
        CFDIs().reporteCFDsMensual(self, nombre_archivo = None, df = None)
    def CFDIsContabilidadCierre(self, nombre_archivo = None, df = None):
        CFDIs().reporteCFDsCierre(self, nombre_archivo = None, df = None)
    def NotaCreditoProveedor(self, nombre_archivo = None, df = None):
        NotaCreditoProveedor(self, nombre_archivo = None, df = None)
    def ReporteInventarioConnect(self, nombre_archivo = None, df = None):
        nombre = nombre_archivo
        data = df
        ReporteInventarioClass(nombre, data)
        
    