import os
import polars as pl
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios
class ReporteInventarioClass:
    def __init__(self, nombre_archivo = None, df = None):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        
        self.nombre_doc = nombre_archivo
        path = os.path.join(self.variables.ruta_Trabajos_kwe, self.nombre_doc)
        mapData = {
            'Id.Inventario':pl.String,
            'FechaInventario':pl.String,
            'Estado':pl.String,
            'Stand':pl.String,
            'NombreStand':pl.String,
            'Id.Sucursal':pl.String,
            'NombreSucursal':pl.String,
            'Id.Almacén':pl.String,
            'NombreAlmacén':pl.String,
            'Observaciones':pl.String,
            'TipoConteo':pl.String,
            'Usuario Alta':pl.String,
            'Usuario Autoriza':pl.String,
            'Usuario Ajusta':pl.String,
            'Fecha Autoriza':pl.String,
            'Fecha Cierre':pl.String,
            'Fecha Ajuste':pl.String,
            'Diferencias':pl.Decimal(20,2),
            'Costo Total':pl.Decimal(20,2)
        }
        if df is None:
            try:
                data = pl.read_excel(path, sheet_id=2, schema_overrides=mapData)
            except:
                data = pl.read_excel(path, sheet_id=1, schema_overrides=mapData)
        else:
            data = df
        
        data = (
            data.with_columns(
                pl.col('Stand').str.split(by=',')
            )
            .explode('Stand')
            .with_columns(
                pl.col('Stand').str.strip_chars()
            )
        )

        data = data.with_columns(
            pl.col('FechaInventario').str.strptime(pl.Datetime, format='%Y-%m-%d %H:%M:%S', strict=False)
            .dt.strftime("%H:%M:%S")
            .alias("HoraInventario")
        )
        
        for columnaFecha in data.columns:
            if 'fecha' in columnaFecha.lower():
                data = data.with_columns(
                    pl.col(columnaFecha).str.to_date(format='%Y-%m-%d %H:%M:%S', strict=False)
                )

        data = data.with_columns(
            pl.col('FechaInventario')
            .map_elements(self.variables.nombre_mes_completo_base_columna, return_dtype=pl.String)
            .alias('Mes')
        )
        data = data.with_columns(
            pl.col('FechaInventario')
            .map_elements(self.variables.nombre_año_completo_base_columna, return_dtype=pl.String)
            .alias('Año')
        )
        data = data.with_columns(
            pl.when(pl.col('Stand').is_null() | (pl.col('Stand') == ''))
            .then(pl.col('NombreAlmacén'))
            .otherwise(pl.col('Stand'))
            .alias('Stand'),
            pl.when(pl.col('Stand').is_null() | (pl.col('Stand') == ''))
            .then(pl.col('NombreAlmacén'))
            .otherwise(pl.lit('STAND-') + pl.col('Stand'))
            .alias('NombreStand')
        )
        data = data.with_columns(
            (pl.col('Stand').cast(pl.String) + '-' + pl.col('NombreAlmacén').cast(pl.String)).alias('IDSTAND')
        )
        data = data.sort("Stand", descending=True)

        self.variables.guardar_datos_dataframe_polar(
                self.nombre_doc, data, self.concesionario
            )