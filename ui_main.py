# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'ui_main.ui'
#
# Created by: PyQt5 UI code generator 5.14.1
#
# WARNING! All changes made in this file will be lost!


from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(400, 300)
        self.tableWidget = QtWidgets.QTableWidget(Dialog)
        self.tableWidget.setGeometry(QtCore.QRect(10, 11, 371, 301))
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(0)
        self.tableWidget.setRowCount(0)
        self.txtCodigo = QtWidgets.QLineEdit(Dialog)
        self.txtCodigo.setGeometry(QtCore.QRect(20, 200, 91, 25))
        self.txtCodigo.setText("")
        self.txtCodigo.setObjectName("txtCodigo")
        self.txtNombre = QtWidgets.QLineEdit(Dialog)
        self.txtNombre.setGeometry(QtCore.QRect(270, 200, 91, 25))
        self.txtNombre.setText("")
        self.txtNombre.setObjectName("txtNombre")
        self.btnAgregar = QtWidgets.QPushButton(Dialog)
        self.btnAgregar.setGeometry(QtCore.QRect(20, 250, 89, 25))
        self.btnAgregar.setObjectName("btnAgregar")
        self.btnEditar = QtWidgets.QPushButton(Dialog)
        self.btnEditar.setGeometry(QtCore.QRect(270, 250, 89, 25))
        self.btnEditar.setObjectName("btnEditar")
        self.btnEliminar = QtWidgets.QPushButton(Dialog)
        self.btnEliminar.setGeometry(QtCore.QRect(150, 270, 89, 25))
        self.btnEliminar.setObjectName("btnEliminar")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.btnAgregar.setText(_translate("Dialog", "agregar"))
        self.btnEditar.setText(_translate("Dialog", "editar"))
        self.btnEliminar.setText(_translate("Dialog", "eliminar"))
