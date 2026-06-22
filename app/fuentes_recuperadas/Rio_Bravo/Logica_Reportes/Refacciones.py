# Source Generated with Decompyle++
# File: Reports_Logic/Rio_Bravo/Logica_Reportes/__pycache__/Refacciones.cpython-310.pyc (Python 3.10)

import os
import pandas as pd
from datetime import *
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from globalModulesShare.ContenedorVariables import Variables

class Refacciones(Variables):
    
    def __init__(self):
        self.nombre_doc = 'RR.xlsx'
        path = os.path.join(Variables().ruta_Trabajo, self.nombre_doc)
        df = pd.read_excel(path, 'Hoja2', **('sheet_name',))
        df = df.replace(';', '-', True, **('to_replace', 'value', 'regex'))
        df.drop([
            '% Margen',
            'Meta Ventas Por Vendedor',
            'Meta Margen Por Vendedor',
            'Meta Cantidad Por Vendedor',
            'Meta Ventas Por Sucursal',
            'Meta Margen Por Sucursal',
            'Meta Cantidad Por Sucursal',
            '% Comisión Por Margen',
            '% Comisión Por Ventas',
            'Comisión Por Margen',
            'Comisión Por Ventas',
            'EsBonificacion',
            'IdUsuario',
            'IdPaquete',
            'Paquete',
            'Descripción Paquete',
            'Cantidad Paquete',
            'Subtotal Paquete',
            'Potencial Total',
            'Tipo de Cambio del día',
            'OCCliente',
            '% Margen Sin Descuento'], 1, True, **('axis', 'inplace'))
        df = df[df.columns[0:93]].copy()
        self.columnas_fecha = df.select_dtypes([
            'datetime64'], **('include',)).columns
    # WARNING: Decompyle incomplete

    
    def Clasificacion_departamentos_refacciones(self, valor_sucursal, valor_departamento_documento):
        departamento_venta = None
        depa = None
        if valor_sucursal.lower() == 'matamoros' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador ' + valor_sucursal.title()
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'trp acuña' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador TRP Acuña'
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'poza rica' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador ' + valor_sucursal.title()
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'nuevo laredo (matriz)' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador NL Matriz'
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'trp nava' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador TRP Nava'
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'valle hermoso' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador ' + valor_sucursal.title()
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'piedras negras' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador ' + valor_sucursal.title()
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'trp reynosa' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador TRP Reynosa'
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'trp nuevo laredo' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador TRP Nuevo Laredo'
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'nuevo laredo (aeropuerto)' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador NL Aeropuerto'
            depa = 'Mostrador'
            return (departamento_venta, depa)
        if None.lower() == 'reynosa' and valor_departamento_documento.lower() == 'refacciones':
            departamento_venta = 'Mostrador ' + valor_sucursal.title()
            depa = 'Mostrador'
        return (departamento_venta, depa)

    
    def Clasificacion_departamentos_servicio(self, valor_sucursal, valor_departamento_documento, departamento_venta, depa):
        if valor_sucursal.lower() == 'matamoros' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio ' + valor_sucursal.title()
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'trp acuña' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio TRP Acuña'
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'poza rica' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio ' + valor_sucursal.title()
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'nuevo laredo (matriz)' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio NL Matriz'
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'trp nava' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio TRP Nava'
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'valle hermoso' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio ' + valor_sucursal.title()
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'piedras negras' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio ' + valor_sucursal.title()
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'trp reynosa' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio TRP Reynosa'
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'trp nuevo laredo' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio TRP Nuevo Laredo'
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'nuevo laredo (aeropuerto)' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio NL Aeropuerto'
            depa = 'Servicio'
            return (departamento_venta, depa)
        if None.lower() == 'reynosa' and valor_departamento_documento.lower() == 'taller de servicio':
            departamento_venta = 'Servicio ' + valor_sucursal.title()
            depa = 'Servicio'
        return (departamento_venta, depa)


