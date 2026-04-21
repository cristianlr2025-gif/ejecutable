# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import traceback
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
from .Logica_Reportes.ServicioDetallado import ServicioDetallado, VentasServicio
from .Logica_Reportes.Refacciones import *
from .Logica_Reportes.Financiero import *
from .Logica_Reportes.VentasPerdidas import VentasPerdidas
from .Logica_Reportes.SaldosBalanzaCartera import SaldosBalanzaCarteraController
from .Logica_Reportes.TrabajoPorTecnicos import TrabajosPorTecnicosController
from .Logica_Reportes.ContabilidadBalanzaComprobacion import *
from .Logica_Reportes.AnexosYMovimientosContabilidad import *
from .Logica_Reportes.Contabilidad import FactSitic_document, Nota_credito_retenido, FactSat_document
from .Logica_Reportes.ContabilidadCarteraClientes import CarteraClientesContabilidad
from .Logica_Reportes.Contabilidad_FacturaProveedoresFormaPago import FacturaProveedoresFormaPago
from .Logica_Reportes.Contabilidad_CYF import CYFCAnalisis, CFDIs
from .Logica_Reportes.BalanzaComprobacionCompleta import BalanzaCompleta
from .Logica_Reportes.Inventario import InventarioContabilidad
from .Logica_Reportes.Refacciones import Ventas
from .Logica_Reportes.NotaCreditoProveedor import NotaCreditoProveedor
from .Logica_Reportes.ReporteInventario import ReporteInventarioClass

class KenworthConnect():
    def __init__(self):
        self.saldosCarteraBalanza = SaldosBalanzaCarteraController()
        self.trabajosTecnicosServicioDetallado  = TrabajosPorTecnicosController()
    def cartera_saldos_kweste1004(self):
        self.saldosCarteraBalanza.cartera()
    def cartera_saldos_kweste2001(self):
        self.saldosCarteraBalanza.cartera2001()
    def balanza_saldos_kweste1004(self):
        self.saldosCarteraBalanza.balanza()
    def balanza_saldos_kweste2001(self):
        self.saldosCarteraBalanza.balanza2001()
    def cartera_saldos_kweste_mes1004(self):
        self.saldosCarteraBalanza.cartera_mes()
    def cartera_saldos_kweste_mes2001(self):
        self.saldosCarteraBalanza.cartera_mes2001()
    def balanza_saldos_kweste_mes1004(self):
        self.saldosCarteraBalanza.balanza_mes()
    def balanza_saldos_kweste_mes2001(self):
        self.saldosCarteraBalanza.balanza_mes2001()
    def Credito(self):
        Credito()
    def Inventario(self):
        Inventario()
    def BackOrders(self):
        BackOrders()
    def SalidasEnVale(self):
        SalidasEnVale()
    def SeguimientoCores(self):
        SeguimientoCores()
    def OrdenesDeServicio(self):
        OrdenesDeServicio().ordenesServicioKWESTE()
    def TrabajosPorEstado(self):
        TrabajosPorEstado()
    def PagoClientes(self):
        PagoClientes()
    def Compras(self):
        Compras()
    def InventarioUnidades(self):
        InventarioUnidades().inventarioKWESTE()
    def ServicioDetallado(self):
        ServicioDetallado().obtenerDocumentoServicioDetallado()
    def ServicioDetalladoTecnicos(self):
        self.trabajosTecnicosServicioDetallado.ejecutarServicioDetallado()
    def TrabajosPorTecnicosFact(self):
        self.trabajosTecnicosServicioDetallado.ejecutarTrabajosPorTecnico()
    def Refacciones(self):
        Refacciones()
    def ResultadosFinancieros(self):
        ResultadosFinancieros()
    def ComprasDetalladoFactSitic(self):
        FactSitic_document().compras_detallado
    def NotasCargoProveedor(self):
        FactSitic_document().notas_cargo_proveedor
    def NcrFactSitic(self):
        Nota_credito_retenido().Ncr
    def FacturasFactSat(self):
        FactSat_document().Facturas
    def NotaCreditoFactSat(self):
        FactSat_document().Nota_de_credito
    def VentasPerdidasMatriz(self):
        VentasPerdidas().venta_perdida_matriz()
    def VentasPerdidasTrebol(self):
        VentasPerdidas().venta_perdida_trebol()
    def VentasPerdidasVeracruz(self):
        VentasPerdidas().venta_perdida_veracruz()
    def VentasPerdidasOrizaba(self):
        VentasPerdidas().venta_perdida_orizaba()
    def VentasPerdidasTehuacan(self):
        VentasPerdidas().venta_perdida_tehuacan()
    def VentasPerdidasVillahermosa(self):
        VentasPerdidas().venta_perdida_villahermosa()
    def VentasPerdidasCoatzacoalcos(self):
        VentasPerdidas().venta_perdida_coatzacoalcos()
    def VentasPerdidasMerida(self):
        VentasPerdidas().venta_perdida_merida()
    def VentasPerdidasOaxaca(self):
        VentasPerdidas().venta_perdida_oaxaca()
    def VentasPerdidasTuxtla1(self):
        VentasPerdidas().venta_perdida_tuxtla1()
    def VentasPerdidasTuxtla2(self):
        VentasPerdidas().venta_perdida_tuxtla2()
    def Ventas(self):
        Ventas()
    def BalanzaComprobacionCierre(self):
        ContabilidadBalanzaComprobacionAnalisis().balanza_comprobacion_cierre()
    def BalanzaComprobacionMensual(self):
        ContabilidadBalanzaComprobacionAnalisis().balanza_comprobacion_Mensual()
    def FondoFijoCajaCierre(self):
        AnexosYMovimientosContabilidadAnalisis().caja_chica_funcion_cierre()
    def FondoFijoCajaMensual(self):
        AnexosYMovimientosContabilidadAnalisis().caja_chica_funcion_mensual()
    def CarteraClientesCierre(self):
        CarteraClientesContabilidad().cartera_clientes_cierre()
    def CarteraClientesMensual(self):
        CarteraClientesContabilidad().cartera_clientes_mensual()
    def DepositosGarantiaCierre(self):
        AnexosYMovimientosContabilidadAnalisis().depositos_garantia_funcion_cierre()
    def DepositosGarantiaMensual(self):
        AnexosYMovimientosContabilidadAnalisis().depositos_garantia_funcion_mensual()
    def AnticipoProveedorCierre(self):
        AnexosYMovimientosContabilidadAnalisis().anticipo_proveedores_funcion_cierre()
    def AnticipoProveedorMensual(self):
        AnexosYMovimientosContabilidadAnalisis().anticipo_proveedores_funcion_mensual()
    def AnexoMovimientoComparativoServicio(self):
        AnexosYMovimientosContabilidadAnalisis().anexos_movimientos_comparativo_servicio()
    def AnexoMovimientoComparativoServicioMensual(self):
        AnexosYMovimientosContabilidadAnalisis().anexos_movimientos_comparativo_servicio_mensual()
    def ServicioMensualKenmex(self):
        AnexosYMovimientosContabilidadAnalisis().servicio_kenmex()
    def ServicioMensualKenmexMensual(self):
        AnexosYMovimientosContabilidadAnalisis().servicio_kenmex_mensual()
    def FacturaProveedorContabilidad(self):
        FacturaProveedoresFormaPago()
    def CYFinter_mensual(self):
        CYFCAnalisis().reporte_cyf_mensual()
    def CYFcierre_mensual(self):
        CYFCAnalisis().reporte_cyf_final()
    def BalanzaCompletaMensual(self):
        BalanzaCompleta().balanza_completa_mensual()
    def BalanzaCompletaCierre(self):
        BalanzaCompleta().balanza_completa_cierre()
    def InventarioUnidadesContabilidadMensual(self):
        InventarioUnidades().inventarioContabilidadMensual()
    def InventarioUnidadesContabilidadCierre(self):
        InventarioUnidades().inventarioContabilidadCierre()
    def InventarioCosteadoContabilidadCierre(self):
        InventarioContabilidad().nomenclaturaInventarioCierre()
    def InventarioCosteadoContabilidadMenusal(self):
        InventarioContabilidad().nomenclaturaInventarioMes()
    def OrdenesDeServicioContabilidad(self):
        OrdenesDeServicio().ordenesServicioKWESTEContabilidad()
    def VentaDeServicioContabilidadMensual(self):
        VentasServicio().reporteVentasServicioMensual()
    def VentaDeServicioContabilidadCierre(self):
        VentasServicio().reporteVentasServicioCierre()
    def CFDIsContabilidadMensual(self):
        CFDIs().reporteCFDsMensual()
    def CFDIsContabilidadCierre(self):
        CFDIs().reporteCFDsCierre()
    def NotaCreditoProveedor(self):
        NotaCreditoProveedor()
    def ReporteInventarioConnect(self):
        ReporteInventarioClass()
        
    