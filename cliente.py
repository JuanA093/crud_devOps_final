import sys

import requests

from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem

from ui_main import Ui_Dialog
 
API_URL = "http://127.0.0.1:8000/api/usuarios/"
 
class MainWindow(QMainWindow, Ui_Dialog):

    def __init__(self):

        super().__init__()

        self.setupUi(self)

        self.load_usuarios()
 
        self.btnAgregar.clicked.connect(self.agregar_usuario)

        self.btnEditar.clicked.connect(self.editar_usuario)

        self.btnEliminar.clicked.connect(self.eliminar_usuario)
 
    def load_usuarios(self):

        response = requests.get(API_URL)

        data = response.json()
 
        self.tableWidget.setRowCount(len(data))

        self.tableWidget.setColumnCount(2)

        self.tableWidget.setHorizontalHeaderLabels(["Código", "Nombre"])
 
        for i, usuario in enumerate(data):

            self.tableWidget.setItem(i, 0, QTableWidgetItem(str(usuario["codigo"])))

            self.tableWidget.setItem(i, 1, QTableWidgetItem(usuario["nombre"]))
 
    def agregar_usuario(self):

        codigo = self.txtCodigo.text()

        nombre = self.txtNombre.text()
 
        requests.post(API_URL, json={

            "codigo": codigo,

            "nombre": nombre

        })
 
        self.load_usuarios()
 
    def editar_usuario(self):

        codigo = self.txtCodigo.text()

        nombre = self.txtNombre.text()
 
        requests.put(API_URL + f"{codigo}/", json={

            "codigo": codigo,

            "nombre": nombre

        })
 
        self.load_usuarios()
 
    def eliminar_usuario(self):

        codigo = self.txtCodigo.text()
 
        requests.delete(API_URL + f"{codigo}/")

        self.load_usuarios()
 
if __name__ == "__main__":

    app = QApplication(sys.argv)

    GUI = MainWindow()

    GUI.show()

    sys.exit(app.exec_())

 
