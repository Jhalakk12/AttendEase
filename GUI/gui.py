import sys
import time
from datetime import date
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QMessageBox,
QLineEdit, QPushButton, QCheckBox)
from PyQt5.uic import loadUi 
class Window(QWidget):
    def __init__(self):
        super(Window, self).__init__()
        loadUi("main.ui", self)
        '''self.mark_attendance_button.clicked.connect(self.mark_attendance)
        self.curr_time.triggered.connect(self.date_time)
        self.curr_date.triggered.connect(self.date_time)


    def date_time(self):
        #current_time = datetime.datetime.now()
        current_time = self.curr_time.time.strftime("%H:%M:%S", time.localtime())
        current_date = self.curr_date.date.today()
        #current_date = self.curr_time.selectedDate().toPyDate()'''
if __name__ == "__main__ ":
    app = QAppplication(sys.argv)
    window = Window()
    window.show
    app.exec_()
