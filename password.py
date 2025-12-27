import typing
from PyQt5.QtWidgets import QMainWindow, QApplication, QLabel,QSlider,QCheckBox,QPushButton
from PyQt5 import QtCore, uic
import sys
from PyQt5 import QtCore
import random

class UI(QMainWindow):
    def __init__(self):
        super(UI,self).__init__()

        # load ui file
        uic.loadUi("password.ui",self)
        self.setWindowTitle('Creat Password!')

        # define widgets
        self.lable=self.findChild(QLabel,"label")
        self.slid=self.findChild(QSlider,"horizontalSlider")
        self.length_lable=self.findChild(QLabel,"Length_lable")
        self.uperbox=self.findChild(QCheckBox,"Uppercase")
        self.lowbox=self.findChild(QCheckBox,"Lowercase")
        self.symbox=self.findChild(QCheckBox,"Symbols")
        self.button=self.findChild(QPushButton,'pushButton')

      

        # set slider properties
        self.slid.setMinimum(6)
        self.slid.setMaximum(20)

        # checkboxes
        self.symbox.stateChanged.connect(self.updatepass)
        self.uperbox.stateChanged.connect(self.updatepass)
        self.lowbox.stateChanged.connect(self.updatepass)
        
        # move the slider
        self.slid.valueChanged.connect(self.slid_it)

        self.button.clicked.connect(lambda: self.generate_password(self.slid.value()))


        # show app
        self.show()
    # slider function
    def slid_it(self,value):
        self.length_lable.setText(f'Password Length {(str(value))}')
        self.generate_password(value)


    # update password when ANY setting changes
    def updatepass(self):
        length = self.slid.value()
        self.length_lable.setText(f"Password Length {length}")
        self.generate_password(length)

    # creat random password
    def generate_password(self,length):

        UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        LOWER = "abcdefghijklmnopqrstuvwxyz"
        SYMBOLS = "!@#$%^&*()_+-=[]{}<>?/|"
        password=""
        if self.uperbox.isChecked():
          password+=UPPER

        if self.lowbox.isChecked():
            password += LOWER

        if self.symbox.isChecked():
            password += SYMBOLS

                # no option selected
        if password == "":
            self.label.setText("Select at least one option!")
            return

        # build password
        password = "".join(random.choice(password) for _ in range(length))

        # display
        self.lable.setText(password)

           
           
# initilize the app
app=QApplication(sys.argv)
UIWindow=UI()
app.exec_()