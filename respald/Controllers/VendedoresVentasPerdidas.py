# ===================
# DESARROLLADOR
# RMPG - LUIS ANGEL VALLEJO PEREZ
# ===================
from PyQt6.QtGui import QIcon, QPixmap, QMouseEvent
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6 import *
from Reports_Logic.globalModulesShare.ContenedorVariables import Variables
from Reports_Logic.ventanaspy.FormularioVendedoresVtasPerdidas import Ui_Ventana
from Reports_Logic.globalModulesShare.documentos_json import*
from Reports_Logic.globalModulesShare.mensajes_alertas import *

class VendedoresVentasPerdidaController(QWidget):
    def __init__(self):
        super().__init__()
        self.idElemento = None
        self.variables = Variables()
        self.ui = Ui_Ventana()
        self.ui.setupUi(self)
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.ui.tabla_listavendedores.setSelectionBehavior(QTableView.SelectionBehavior.SelectRows)
        self.ui.tabla_listavendedores.setSelectionMode(QTableView.SelectionMode.SingleSelection)
        self.ui.tabla_listavendedores.setAlternatingRowColors(True)
        self.ui.tabla_listavendedores.setSortingEnabled(True)
        self.ui.tabla_listavendedores.setShowGrid(False)
        self.ui.tabla_listavendedores.verticalHeader().setVisible(True)
        self.ui.tabla_listavendedores.horizontalHeader().setStretchLastSection(True)
        self.ui.tabla_listavendedores.resizeColumnsToContents()
        self.consultarDatosJson()
        self.ui.btn_cancelar.clicked.connect(lambda: self.close())
        self.ui.tabla_listavendedores.clicked.connect(self.on_celda_clicada)
        self.ui.btn_agregar.clicked.connect(self.agregarNuevoObjeto)
        self.ui.btn_eliminar.clicked.connect(self.eliminarObjeto)
    def consultarDatosJson(self):
        documentoInicialDevuelto = self.crearJsonInicial(self.variables.help_directory, self.variables.ventasPerdidasKWESTE)
        if documentoInicialDevuelto:
            tabla = pd.DataFrame(documentoInicialDevuelto)
        else:
            tabla = pd.DataFrame(columns=['id', 'Vendedor', 'Departamento'])
        self.mostrarEnTabla(tabla)
    def crearJsonInicial(self, rutaBase, nombreDocumento):
        documentoInicial = creacion_json(ruta=rutaBase, nombre=nombreDocumento).comprobar_existencia
        return documentoInicial
    def mostrarEnTabla(self, datos):
        modelo = ModeloDeTabla(datos=datos)
        self.ui.tabla_listavendedores.setModel(modelo)
        self.ui.tabla_listavendedores.resizeColumnsToContents()
    def on_celda_clicada(self, index):
        """Obtiene toda la fila cuando se hace clic en cualquier celda"""
        try:
            modelo = self.ui.tabla_listavendedores.model()
            fila = index.row()
            datos_fila = {}
            for columna in range(modelo.columnCount()):
                nombre_columna = modelo.headerData(columna, Qt.Orientation.Horizontal)
                valor = modelo.index(fila, columna).data()
                datos_fila[nombre_columna] = valor
            self.ui.txt_nombrevendedor.setText(datos_fila["Vendedor"])
            self.ui.txt_departamento.setText(datos_fila["Departamento"])
            self.idElemento = datos_fila["ID"]
        except Exception as e:
            print(f"Error al obtener datos de la fila: {e}")
    def agregarNuevoObjeto(self):
        nombre = self.ui.txt_nombrevendedor.text().strip()
        departamento = self.ui.opciones_departamentos.currentText().strip()
        if not nombre:
            Mensajes_Alertas("INTENTO DE ALMACENAMIENTO",
                             "No se logro almacenar la información en la base de datos",
                             QMessageBox.Icon.Information,
                             None,
                             botones=[
                                 ("Aceptar", self.Aceptar_callback)
                                 ]
                             ).mostrar
            return
        objeto = {
            "Usuario": nombre,
            "Departamento": departamento
        }
        creacion_json(self.variables.help_directory, nombre=self.variables.ventasPerdidasKWESTE, objeto=objeto).agregar_json
        try:
            self.consultarDatosJson()
        except:
            pass
    def eliminarObjeto(self):
        if self.idElemento == None:
            Mensajes_Alertas("INTENTO AL ELIMINAR EL OBJETO",
                             "No se a seleccionado ningun registro de la tabla para poder eliminar el registro de la base de datos.",
                             QMessageBox.Icon.Information,
                             None,
                             botones=[
                                 ("Aceptar", self.Aceptar_callback)
                                 ]
                             ).mostrar
            return
        elemento = {
            "id": self.idElemento
        }
        creacion_json(self.variables.help_directory, self.variables.ventasPerdidasKWESTE, elemento).eliminar_datos_json
        self.idElemento = None
        try:
            self.consultarDatosJson()
        except:
            pass
    def Aceptar_callback(self):
        pass
class ModeloDeTabla(QAbstractTableModel):
    def __init__(self, datos):
        super().__init__()
        
        self.datos = datos
        
        self.encabezados_personalizados = {
            'id': 'ID',
            'Usuario': 'Vendedor', 
            'Departamento': 'Departamento'
        }
        
    def rowCount(self, parent = None):
        return self.datos.shape[0]
    
    def columnCount(self, parent = None):
        return self.datos.shape[1]
    
    def data(self, index, role = Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        if role == Qt.ItemDataRole.DisplayRole:
            value = self.datos.iloc[index.row(), index.column()]
            if pd.isna(value):
                return ""
            elif isinstance(value, (int, float)):
                return f'{value:,.2f}'
            else:
                return str(value)
        elif role == Qt.ItemDataRole.TextAlignmentRole:
            value = self.datos.iloc[index.row(), index.column()]
            if isinstance(value, (int, float)):
                return Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
            else:
                return Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        return None
    
    def headerData(self, section, orientation, role = Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            if orientation == Qt.Orientation.Horizontal:
                nombreColumnaOriginal = str(self.datos.columns[section])
                return self.encabezados_personalizados.get(nombreColumnaOriginal, nombreColumnaOriginal)
            elif orientation == Qt.Orientation.Vertical:
                return str(self.datos.index[section] + 1) 
        return None
    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VendedoresVentasPerdidaController()
    window.show()
    sys.exit(app.exec())
        