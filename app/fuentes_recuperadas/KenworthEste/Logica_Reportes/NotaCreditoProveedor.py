import os
import polars as pl
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios

class NotaCreditoProveedor:
    def __init__(self, nombre_archivo = None, df = None):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        self.nombre_doc = nombre_archivo
        path = os.path.join(self.variables.ruta_Trabajos_kwe, self.nombre_doc)
        schemaEstipulado={
            'Id Nota Crédito': pl.String,
            'Folio':pl.String,
            'Serie':pl.String,
            'Número Completo':pl.String,
            'Id Tipo Nota':pl.String,
            'Tipo Nota':pl.String,
            'Id Proveedor':pl.String,
            'Proveedor':pl.String,
            'Fecha':pl.String,
            'Fecha Documento':pl.String,
            'Fecha Cancelación':pl.String,
            'Estado':pl.String,
            'Id Sucursal':pl.String,
            'Sucursal':pl.String,
            'Id Moneda Docto':pl.String,
            'Moneda Docto':pl.String,
            'Tipo Cambio':pl.Int8,
            'Folio Detalle NC':pl.String,
            'Folio Partida Compra':pl.String,
            'Id Articulo':pl.String,
            'Núm. Artículo':pl.String,
            'Artículo':pl.String,
            'Id Art. Ctrl. Cores':pl.String,
            'Id Departamento':pl.Int64,
            'Departamento':pl.String,
            'Cantidad Pedida':pl.Int64,
            'Cantidad Surtida':pl.Int64,
            'Cantidad Por Remplazar':pl.Int64,
            'Costo Inicial':pl.Decimal(20,2),
            'Costo Unitario':pl.Decimal(20,2),
            'Descto Unitario':pl.Decimal(20,2),
            'Costo Final':pl.Decimal(20,2),
            'Subtotal':pl.Decimal(20,2),
            'Subtotal Sin Remplazar':pl.Decimal(20,2),
            'Impuestos':pl.Decimal(20,2),
            'Total':pl.Decimal(20,2),
            'CostoTotal':pl.Decimal(20,2),
            'Descuentos':pl.Decimal(20,2),
            'Retenciones':pl.Decimal(20,2),
            'Folio Factura Compra':pl.String,
            'Núm. Fact. Compra':pl.String,
            'Id Centro Costo':pl.String,
            'Centro de Costos':pl.String,
            'Id Almacen':pl.String,
            'Almacén':pl.String,
            'Concepto':pl.String,
            'Id Motivo':pl.String,
            'Id Folio Pago':pl.String,
            'Id Usuario Alta':pl.String,
            'Usuario':pl.String,
            'Generada Por Provisión':pl.String,
            'Provisional':pl.String,
            'Folio Partida NC Origen':pl.String,
            'Id Nota Crédito Origen':pl.String,
            'Folio NCP Origen':pl.String,
            'Serie NCP Origen':pl.String,
            'Número Completo NCP Origen':pl.String,
            'Fecha NCP Origen':pl.String,
            'UUID':pl.String,
            'Folio E-SODA':pl.String,
            'Fecha E-SODA':pl.String,
            'Total Sin Remplazar':pl.Decimal(20,2),
            'Fecha Reemplazo':pl.String
        }
        Hoy = self.variables.date_movement_config_document()
        if df is None:
            try:
                oDocumento = pl.read_excel(path, sheet_id=2, schema_overrides=schemaEstipulado)
            except:
                oDocumento = pl.read_excel(path, sheet_id=1, schema_overrides=schemaEstipulado)
        else:
            oDocumento = df
        
        for columnaFecha in oDocumento.columns:
            if 'fecha' in columnaFecha.lower():
                oDocumento = oDocumento.with_columns(
                    pl.col(columnaFecha).str.to_date(format='%Y-%m-%d %H:%M:%S', strict=False)
                )

        oDocumento = oDocumento.with_columns(
            pl.col('Fecha Documento')
            .map_elements(self.variables.nombre_mes_completo_base_columna, return_dtype=pl.String)
            .alias('Mes')
        )
        oDocumento = oDocumento.with_columns(
            pl.col('Fecha Documento')
            .map_elements(self.variables.nombre_año_completo_base_columna, return_dtype=pl.String)
            .alias('Año')
        )
        oDocumento = oDocumento.with_columns(
            pl.max_horizontal(
                0, 
                (pl.lit(Hoy) - pl.col('Fecha Documento')).dt.total_days()
            ).alias('Antigüedad')
        )
        oDocumento = oDocumento.with_columns(
            pl.when(pl.col('Antigüedad') <= 30)
            .then(pl.lit('1 a 30 días'))
            .when((pl.col('Antigüedad') > 30) & (pl.col('Antigüedad') <= 60))
            .then(pl.lit('31 a 60 días'))
            .when((pl.col('Antigüedad') > 61) & (pl.col('Antigüedad') <= 90))
            .then(pl.lit('61 a 90 días'))
            .when(pl.col('Antigüedad') > 90)
            .then(pl.lit('Mas de 90 días'))
            .otherwise(pl.lit('Sin Clasificar'))
            .alias('Clas. Antigüedad')
        )
        self.variables.guardar_datos_dataframe_polar(
                self.nombre_doc, oDocumento, self.concesionario
            )
