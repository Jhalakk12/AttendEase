import sys
import time
from datetime import date
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QMessageBox,
QLineEdit, QPushButton, QCheckBox, QTimeEdit, QDateEdit)
from PyQt5.uic import loadUi 

class Window(QWidget):
    
    def __init__(self):
        super(Window, self).__init__()
        try:
            loadUi("main.ui", self)
            self.mark_attendance_button.clicked.connect(self.mark_attendance)
            print("UI loaded successfully.")
        except Exception as e:
            print(f"Error loading UI: {e}")
            sys.exit(1)
        try:
            self.mark_attendance_button.clicked.connect(self.mark_attendance)
            self.curr_time.timeChanged.connect(self.date_time)
            self.curr_date.dateChanged.connect(self.date_time)
        except AttributeError as e:
            print(f"Error connecting signals: {e}")
            sys.exit(1)


    def date_time(self):

        try:
            current_time = self.curr_time.time().toString("HH:mm:ss")
            current_date = self.curr_date.date().toString("yyyy-MM-dd")
        except Exception as e:
            print(f"Error getting date/time: {e}")

    def mark_attendance(self):
        try:
            QMessageBox.information(self, "Attendance", "Attendance marked!")

        except Exception as e:
            print(f"Error marking attendance: {e}")


if __name__ == "__main__ ":
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec_())
