import sys
import cv2
import numpy as np
import face_recognition
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QVBoxLayout, QWidget, QFileDialog
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import Qt
import pandas as pd
from datetime import datetime

class FaceIdentificationAttendanceApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Face Identification Attendance System')
        self.setGeometry(100, 100, 800, 600)

        self.known_face_encodings = []
        self.known_face_names = []
        self.load_known_faces()

        self.init_ui()

    def init_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.layout = QVBoxLayout()
        self.central_widget.setLayout(self.layout)

        self.image_label = QLabel('No image loaded')
        self.layout.addWidget(self.image_label)

        self.load_button = QPushButton('Load Image')
        self.load_button.clicked.connect(self.load_image)
        self.layout.addWidget(self.load_button)

        self.mark_attendance_button = QPushButton('Mark Attendance')
        self.mark_attendance_button.clicked.connect(self.mark_attendance)
        self.layout.addWidget(self.mark_attendance_button)

        self.status_label = QLabel('')
        self.layout.addWidget(self.status_label)

    def load_known_faces(self):
        for filename in os.listdir('known_faces'):
            if filename.endswith(('.png', '.jpg', '.jpeg')):
                image_path = os.path.join('known_faces', filename)
                image = face_recognition.load_image_file(image_path)
                encoding = face_recognition.face_encodings(image)[0]
                name = os.path.splitext(filename)[0]
                self.known_face_encodings.append(encoding)
                self.known_face_names.append(name)

    def load_image(self):
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getOpenFileName(self, 'Open Image File', '', 'Images (*.png *.xpm *.jpg);;All Files (*)', options=options)
        if file_path:
            self.image_path = file_path
            self.display_image(file_path)
            self.status_label.setText('Image loaded successfully')

    def display_image(self, path):
        image = QImage(path)
        pixmap = QPixmap(image)
        self.image_label.setPixmap(pixmap)

    def mark_attendance(self):
        if not hasattr(self, 'image_path'):
            self.status_label.setText('No image loaded')
            return
        
        img = cv2.imread(self.image_path)
        rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        face_locations = face_recognition.face_locations(rgb_img)
        face_encodings = face_recognition.face_encodings(rgb_img, face_locations)
        
        names = []
        for face_encoding in face_encodings:
            matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding)
            name = "Unknown"
            if True in matches:
                first_match_index = matches.index(True)
                name = self.known_face_names[first_match_index]
            names.append(name)
        
        for (top, right, bottom, left), name in zip(face_locations, names):
            cv2.rectangle(img, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(img, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        
        self.display_result(img)
        self.save_attendance(names)

    def display_result(self, img):
        height, width, channel = img.shape
        bytes_per_line = 3 * width
        q_img = QImage(img.data, width, height, bytes_per_line, QImage.Format_RGB888).rgbSwapped()
        pixmap = QPixmap.fromImage(q_img)
        self.image_label.setPixmap(pixmap)

    def save_attendance(self, names):
        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")

        attendance_file = 'attendance.csv'
        df = pd.DataFrame(columns=['Date', 'Time', 'Name'])
        
        if os.path.exists(attendance_file):
            df = pd.read_csv(attendance_file)

        for name in names:
            if name != "Unknown":
                df = df.append({'Date': date_str, 'Time': time_str, 'Name': name}, ignore_index=True)

        df.to_csv(attendance_file, index=False)
        self.status_label.setText('Attendance marked successfully')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = FaceIdentificationAttendanceApp()
    window.show()
    sys.exit(app.exec_())

