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



def train_model():
    faces = []
    labels = []
    userlist = os.listdir('static/faces')

    for user in userlist:
        for img_name in os.listdir(f'static/faces/{user}'):
            img = cv2.imread(f'static/faces/{user}/{img_name}')
            resized_face = cv2.resize(img, (50,50))
            faces.append(resized_face.ravel())
            labels.append(user)

    faces = np.array(faces)
    knn = KNeighborsClassifier(n_neighbors = 10)
    knn.fit(faces, labels)
    joblib.dump(knn, 'static/face_recognition_model.pkl')
    print('Model trained and saved as face_recognition_model.pkl')




def start():

i    if 'face_recognition_model.pkl' not in os.listdir('static'):
        print('There is no trained model in the static folder. Please add a new face to continue.')
        return


    cap = cv2.VideoCapture(0)
    print("camera open properly")
    img_background = np.zeros((720, 1280, 3), dtype=np.uint8)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("failed to grab frame")
            break
        faces = extract_faces(frame)
        if len(faces) > 0:
            (x, y, w, h) = faces[0]
            cv2.rectangle(frame, (x, y), (x+w, y+h), (86, 32, 251), 1)
            cv2.rectangle(frame, (x, y), (x+w, y-40), (86, 32, 251), -1)
            face = cv2.resize(frame[y:y+h, x:x+w], face_size)
            identified_person = identify_face(face.reshape(1, -1))
            if identified_person:
                cv2.rectangle(frame, (x,y), (x+w, y+h), (0,0,255), 1)
                cv2.rectangle(frame,(x,y),(x+w,y+h),(50,50,255),2)
                cv2.rectangle(frame,(x,y-40),(x+w,y),(50,50,255),-1)
                cv2.putText(frame, f'{identified_person}', (x,y-15), cv2.FONT_HERSHEY_COMPLEX, 1, (255,255,255), 1)


        img_background[162:162 + 480, 55:55 + 640] = frame
        cv2.imshow('Face Recognition', img_background)

        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()



def add():
    new_user_name = input("enter username")
    new_user_id = input('enter user id')
    user_img_folder = f'static/faces/{new_user_name}_{new_user_id}'

    if not os.path.isdir(user_img_folder):
        os.makedirs(user_img_folder)

    i, j = 0, 0
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()

        if not ret:
            print("failed to grab frame")
            break

        faces = extract_faces(frame)
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 20), 2)
            cv2.putText(frame, f'Images Captured: {i}/{no_of_images}', (30, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 20), 2, cv2.LINE_AA)
            if i < no_of_images:
                if j % 5 == 0:
                    name = f'{new_user_name}_{i}.jpg'
                    cv2.imwrite(f'{user_img_folder}/{name}', frame[y:y+h, x:x+w])
                    i += 1
            j += 1

        if i >= no_of_images:
            break

        cv2.imshow('Adding new User', frame)
        key = cv2.waitKey(1)
        if key == 27:
            break
    cap.release()
    cv2.destroyAllWindows()

    print('Training Model')
    train_model()

if __name__ == "__main__":
    add()
    start()
    
