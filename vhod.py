

from PyQt6 import QtCore, QtGui, QtWidgets

from admin_window import Ui_Form
from bd import vhod
from client_win import Ui_Form6


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(500, 426)
        self.MainWindow = MainWindow
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.pushButton = QtWidgets.QPushButton(parent=self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(170, 190, 75, 23))
        self.pushButton.setObjectName("pushButton")
        self.lineEdit = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(160, 120, 113, 20))
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit_2 = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(160, 150, 113, 20))
        self.lineEdit_2.setObjectName("lineEdit_2")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 500, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.pushButton.clicked.connect(self.vhod)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "авторизация"))
        self.pushButton.setText(_translate("MainWindow", "войти"))

    def vhod(self):
        login = self.lineEdit.text().strip()
        password = self.lineEdit_2.text().strip()
        if not login or not password:
            self.message("ошибка","заполните все поля")
            return
        result = vhod(login, password)
        if result['success']:
            self.message("успешно",result['message'])
            user_id=result['user_data']['id']
            role = result['user_data']['role']
            if role == "админ":
                self.open_adm(user_id)
            elif role == "клиент":
                self.open_cli(user_id)
        else:
            self.message("ошибка", result['message'])

    def message(self,title,message):
        mcg = QtWidgets.QMessageBox()
        mcg.setWindowTitle(title)
        mcg.setText(message)
        mcg.exec()

    def open_adm(self, user_id):
        self.adm_win = QtWidgets.QMainWindow()
        self.ui_adm = Ui_Form()
        self.ui_adm.setupUi(self.adm_win, user_id)
        self.MainWindow.close()
        self.adm_win.show()

    def open_cli(self, user_id):
        self.cl_win = QtWidgets.QMainWindow()
        self.ui_cl = Ui_Form6()
        self.ui_cl.setupUi(self.cl_win, user_id)
        self.MainWindow.close()
        self.cl_win.show()
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
