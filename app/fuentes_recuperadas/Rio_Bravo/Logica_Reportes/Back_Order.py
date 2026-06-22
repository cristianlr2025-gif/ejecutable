# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/Back_Order.cpython-311.pyc (Python 3.11)

'''
DESARROLLADOR
LUIS A. PEREZ
'''
import os
import pandas as pd
import numpy as np
from globalModulesShare.ContenedorVariables import Variables
from globalModulesShare.ConcesionariosModel import Concesionarios

class BackOrder(Variables):
    
    def __init__(self):
        pass
    # WARNING: Decompyle incomplete

    
    def convertir_a_cero(self, valor):
        if valor < 0:
            return 0


