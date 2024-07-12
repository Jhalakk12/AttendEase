import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QMessageBox,
QLineEdit, QPushButton, QCheckBox)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from Registration import CreateNewUser
class LoginUI(QWidget):
    def __init__(self):
        super().__init__() 
        self.initializeUI()

    def initializeUI(self):
        self.setGeometry(100, 100, 400, 230)
        self.setWindowTitle('3.1 – Login GUI')
        self.loginUserInterface()
        self.show() 

    def loginUserInterface(self):
        login_label = QLabel(self)
        login_label.setText("login")
        login_label.move(180, 10)
        login_label.setFont(QFont('Arial', 20))
        name_label = QLabel("username:", self)
        name_label.move(30, 60)
        self.name_entry = QLineEdit(self)
        self.name_entry.move(110, 60)
        self.name_entry.resize(220, 20)
        password_label = QLabel("password:", self)
        password_label.move(30, 90)
        self.password_entry = QLineEdit(self)
        self.password_entry.move(110, 90)
        self.password_entry.resize(220, 20)

        sign_in_button = QPushButton('login', self)
        sign_in_button.move(100, 140)
        sign_in_button.resize(200, 40)
        sign_in_button.clicked.connect(self.clickLogin)
        show_pswd_cb = QCheckBox("show password", self)
        show_pswd_cb.move(110, 115)
        show_pswd_cb.stateChanged.connect(self.showPassword)
        show_pswd_cb.toggle()
        show_pswd_cb.setChecked(False)

    def clickLogin(self): 
        users = {}
        try:
            with open("filesusers.txt",'r') as f:
                for line in f:
                    user_fields = line.split(" ")
                    username = user_fields[0]
                    password = user_fields[1].strip('\n')
                    users[username] = password
        except FileNotFoundError:
            print("The file does not exist. Creating new file.")
            f = open("filesusers.txt", "w")

        username = self.name_entry.text()
        password = self.password_entry.text()
        if (username, password) in users.items():
            QMessageBox.information(self, "Login Succesful!","Login Succesful!",QMessageBox.Ok, QMessageBox.Ok)
            self.close()

        else:
            QMessageBox.warning(self, "Error Message","Username or Password is incorrect",QMessageBox.Close, QMessageBox.Close)
            create_msg = QMessageBox.question(self, "Create User?", QMessageBox.No | QMessageBox.Yes,QMessageBox.Yes)
          
        #  if create_msg == QMessageBox.Yes:
         #       quit_msg = QMessageBox.question(self, "Quit Application?","Are you sure you want to Quit?", QMessageBox.No | QMessageBox.Yes,QMessag    eBox.Yes)
          #if quit_msg == QMessageBox.Yes:
           #   event.accept()
          #else:
           #   event.ignore()quit_msg = QMessageBox.question(self, "Quit Application?","Are you sure you want to Quit?", QMessageBox.No | QMessageBox.Yes,QMessageBox.Yes)
         # if quit_msg == QMessageBox.Yes:
          #    event.accept()
         # else:
          #    event.ignore()
           #     event.accept()
            #else:
             #   event.ignore()    
    def showPassword(self, state):
        if state == Qt.Checked:
            self.password_entry.setEchoMode(QLineEdit.Normal)
        else:
            self.password_entry.setEchoMode(QLineEdit.Password)

    def createNewUser(self):
        self.createe_new_user_dialog = CreateNewUser()
        self.createe_new_user_dialog.show()

    def closeEvent(self, event):
        quit_msg = QMessageBox.question(self, "Quit Application?","Are you sure you want to Quit?", QMessageBox.No | QMessageBox.Yes,QMessageBox.Yes)
        if quit_msg == QMessageBox.Yes:
            event.accept() 
        else:
            event.ignore() 
if __name__ == '__main__':
    app = QApplication(sys.argv) 
    window = LoginUI() 
    sys.exit(app.exec_())












    not_a_member = QLabel("not a member?", self)
    not_a_member.move(70, 200)
    sign_up = QPushButton("sign up", self)
    sign_up.move(160, 195)
    sign_up.clicked.connect(self.createNewUser)

































