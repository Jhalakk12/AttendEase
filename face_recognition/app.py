import cv2
import os
from datetime import date, datetime
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
import pandas as pd
import joblib

no_of_images = 50
face_size = (50,50)

face_detector = cv2.CascadeClassifier('C:/Users/ASUS/project1/face_recognition/haarcascade_frontalface_default.xml')

current_date = date.today ().strftime("%m_%d_%y")


'''if not os.path.isdir('Attendance'):
    os.makedirs('Attendance')'''
if not os.path.isdir('static'):
    os.makedirs('static')
if not os.path.isdir('static/faces'):
    os.makedirs('static/faces')
'''if f'Attendance-{current_date}.csv' not in os.listdir('Attendance'):
    with open(f'Attendance/Attendance-{current_date}.csv', 'w') as f:
        f.write('Name,Roll,Time')'''

def extract_faces(img):
    if img is None:
        return[]

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    face_points = face_detector.detectMultiScale(gray, 1.2, 5, minSize = (20, 20))

    return face_points


def identify_face(face_array):
    model = joblib.load('static/face_recognition_model.pkl')
    return model.predict(face_array)
