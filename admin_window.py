from functools import partial

from PyQt6 import QtCore, QtGui, QtWidgets

from bd import kart,imya,summa
from dob_win import Ui_Form2
from red_window import Ui_Form5
from zakaz import Ui_Form4


class Ui_Form(object):
    def setupUi(self, Form, user_id):
        Form.setObjectName("Form")
        Form.resize(822, 612)
        self.user_id = user_id
        self.scrollArea = QtWidgets.QScrollArea(parent=Form)
        self.scrollArea.setGeometry(QtCore.QRect(10, 80, 801, 381))
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setObjectName("scrollArea")
        self.scrollAreaWidgetContents = QtWidgets.QWidget()
        self.scrollAreaWidgetContents.setGeometry(QtCore.QRect(0, 0, 799, 379))
        self.scrollAreaWidgetContents.setObjectName("scrollAreaWidgetContents")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.productlayout = QtWidgets.QVBoxLayout()
        self.productlayout.setObjectName("productlayout")
        self.verticalLayout_2.addLayout(self.productlayout)
        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.label = QtWidgets.QLabel(parent=Form)
        self.label.setGeometry(QtCore.QRect(580, 50, 231, 21))
        self.label.setObjectName("label")

        self.pushButton = QtWidgets.QPushButton(parent=Form)
        self.pushButton.setGeometry(QtCore.QRect(20, 460, 75, 23))
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_2.setGeometry(QtCore.QRect(130, 460, 75, 23))
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_3 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_3.setGeometry(QtCore.QRect(250, 460, 101, 23))
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_4 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_4.setGeometry(QtCore.QRect(410, 460, 91, 23))
        self.pushButton_4.setObjectName("pushButton_3")
        self.comboBox = QtWidgets.QComboBox(parent=Form)
        self.comboBox.setGeometry(QtCore.QRect(40, 10, 111, 22))
        self.comboBox.setObjectName("comboBox")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.lineEdit = QtWidgets.QLineEdit(parent=Form)
        self.lineEdit.setGeometry(QtCore.QRect(520, 10, 113, 20))
        self.lineEdit.setObjectName("lineEdit")
        self.kartochka()
        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)
        self.lineEdit.textChanged.connect(self.poisk)
        self.comboBox.currentIndexChanged.connect(self.kartochka)
        self.pushButton.clicked.connect(self.open_dob)
        self.imya1()
        self.pushButton_3.clicked.connect(self.open_red)
    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "админское окно"))
        self.pushButton.setText(_translate("Form", "добавить"))
        self.pushButton_2.setText(_translate("Form", "удалить"))
        self.pushButton_3.setText(_translate("Form", "редактировать"))
        self.pushButton_4.setText(_translate("Form", "заказы"))
        self.comboBox.setItemText(0, _translate("Form", "без сортировки"))
        self.comboBox.setItemText(1, _translate("Form", "по возрастанию цены"))
        self.comboBox.setItemText(2, _translate("Form", "по убыванию цены"))
        self.lineEdit.setPlaceholderText(_translate("Form", "поиск"))
        self.label.setText(_translate("Form", "добро пожаловать"))
    def poisk(self):
        for i in range(self.productlayout.count()):
            w = self.productlayout.itemAt(i).widget()
            w.setVisible(self.lineEdit.text().lower() in w.property("alvi"))
    def kartochka(self):
        sort = ""

        if self.comboBox.currentIndex() == 0:
            sort = " "
        elif self.comboBox.currentIndex() == 1:
            sort = " ORDER BY data DESC"
        elif self.comboBox.currentIndex() == 2:
            sort = " ORDER BY data ASC"




        while self.productlayout.count():
            self.productlayout.itemAt(0).widget().deleteLater()
            self.productlayout.takeAt(0)

        product = kart(sort)

        for arr in product:
            id, name, foto, price, skidka,data = arr

            price = float(price)
            skidka = float(skidka)
            new_price = price - (price * skidka /100 )
            card = QtWidgets.QWidget()
            card.setProperty("alvi", name.lower())
            layout = QtWidgets.QHBoxLayout(card)
            image = QtWidgets.QLabel()
            pixmap = QtGui.QPixmap(foto)
            image.setPixmap(pixmap)
            image.setScaledContents(True)
            image.setFixedSize(120,120)
            info = QtWidgets.QLabel(
                f"айдишник:{id}<br>"
                f"название:{name}<br>"
                f"цена:<s>{int(price)}</s> {int(new_price)}<br>"
                f"дата создания: {data}"
            )
            info.setTextFormat(QtCore.Qt.TextFormat.RichText)
            skidka = QtWidgets.QLabel(
                f"скидка:{int(skidka)}%<br>"
            )
            skidka.setTextFormat(QtCore.Qt.TextFormat.RichText)
            pushbutton = QtWidgets.QPushButton("купить")
            pushbutton.clicked.connect(partial(self.open_zakaz, id))
            layout.addWidget(image)

            layout.addWidget(info)
            layout.addWidget(skidka)
            layout.addWidget(pushbutton)
            self.productlayout.addWidget(card)

    def imya1(self):
        name = imya(self.user_id)
        self.label.setText(f"добро пожаловать,{name}")


    def open_dob(self):
        self.dob_win = QtWidgets.QMainWindow()
        self.ui_dob = Ui_Form2()
        self.ui_dob.setupUi(self.dob_win, admin_ui = self)
        self.dob_win.show()

    def open_zakaz(self, id_infa):
        self.zak_win = QtWidgets.QMainWindow()
        self.ui_zak = Ui_Form4()

        self.ui_zak.setupUi(self.zak_win,admin_ui=self,id_infa=id_infa, user_id = self.user_id)
        self.zak_win.show()

    def open_red(self):
        self.red_win = QtWidgets.QMainWindow()
        self.ui_red = Ui_Form5()
        self.ui_red.setupUi(self.red_win, admin_ui = self)
        self.red_win.show()