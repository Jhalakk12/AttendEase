from PyQt5.uic import loadUi 
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import pyqtSlot, QTimer, QDate, Qt
from PyQt5.QtWidgets import QDialog, QMessageBox
import recognition
import numpy as np
import datetime
import os
import csv

class UI_MainWindow():
    def __init__(self):
        super(UI_MainWindow, self).__init__()
        loadUi("./AttendEase.ui", self)

        now = QDate.currentdate()
        current_date = now.toString('dd dd MMM yyyy')
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        self.Date_label.setText(current_date)
        self.Time_label.setText(current_time)
        self.image = none
    
    @pyqtSlot()
    def video_capturing():
        print("hi")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    mainWindow = QtWidgets.QDialog()
    mainWindow.show()
    sys.exit(app.exec_())
