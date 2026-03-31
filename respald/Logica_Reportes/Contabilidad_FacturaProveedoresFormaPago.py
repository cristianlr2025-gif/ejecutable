# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
import os
import pandas as pd
from ...globalModulesShare.ContenedorVariables import Variables
from ...globalModulesShare.ConcesionariosModel import Concesionarios


class FacturaProveedoresFormaPago:
    def __init__(self):
        self.concesionario = Concesionarios().concesionarioEste
        self.variables = Variables()
        
        self.nombre_doc = 'FPC.xlsx'

        path = os.path.join(self.variables.ruta_Trabajos_kwe,self.nombre_doc)
        df = pd.read_excel(path, sheet_name='Hoja2')
        df = df.replace(to_replace=';', value='-', regex=True)
        unicos = df['Id Proveedor'].unique()
        df_depurado = pd.DataFrame(unicos, columns=['Id Proveedor'])
        df_depurado = 'P-' + df_depurado['Id Proveedor'].astype(str)
        
        self.variables.guardar_datos_dataframe(self.nombre_doc, df_depurado, self.concesionario)