import cv2
import os
from datetime import date, datetime
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
import pandas as pd
import joblib
from flask import Flask, request, render_template


app = Flask(__name__)

no_of_images = 50
face_size = (50,50)
backgroundimg = cv2.imread("//wsl.localhost/Ubuntu/home/vanshika/webootcamp/project1/face_recognition/backgroundimg.jpg")
face_detector = cv2.CascadeClassifier('C:/Users/ASUS/project1/face_recognition/haarcascade_frontalface_default.xml')

current_date = date.today ().strftime("%m_%d_%y")

if not os.path.isdir('Attendance'):
    os.makedirs('Attendance')
if not os.path.isdir('static'):
    os.makedirs('static')
if not os.path.isdir('static/faces'):
    os.makedirs('static/faces')
if f'Attendance-{current_date}.csv' not in os.listdir('Attendance'):
    with open(f'Attendance/Attendance-{current_date}.csv', 'w') as f:
        f.write('Name,Roll_no,Time')


def total_reg():
    return len(os.listdir('static/faces'))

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
            resized_face = cv2.resize(img, face_size)
            faces.append(resized_face.ravel())
            labels.append(user)
    
    faces = np.array(faces)
    knn = KNeighborsClassifier(n_neighbors = 10)
    knn.fit(faces, labels)
    joblib.dump(knn, 'static/face_recognition_model.pkl')  
    print('Model trained and saved as face_recognition_model.pkl')

def extract_attendance():
    data_file = pd.read_csv(f'Attendance/Attendance - {current_date}.csv')
    names = data_file['Name']
    roll_no = data_file['Roll_no']
    _time = data_file['Time']
    size_of_file = len(data_file)

    return names, roll_no, _time, size_of_file

def add_attendance(name):
    username = name.split('_')[0]
    userid = name.split('_')[1]
    current_time = datetime.now().strftime("%H:%M:%S")

    data_file = pd.read_csv(f'Attendance/Attendance-{current_date}.csv')
    if int(userid) not in list(data_file['Roll_no']):
        with open(f'Attendance/Attendance-{current_date}.csv', 'a') as f:
            f.write(f'\n{username},{userid},{current_time}')

def getallusers():
    userlist = os.listdir('static/faces')
    names = []
    roll_no_lst = []
    size = len(userlist)

    for i in userlist:
        name, roll_no = i.split('_')
        names.append(name)
        roll_no_lst.append(roll_no)

    return userlist, names, roll_no_lst, size

@app.route('/')
def frontend():
    names, roll_no_lst, time, l = extract_attendance()

    if 'face_recognition_model.pkl' not in os.listdir('static'):
        return render_template('home.html', names = names, roll_no = roll_no_lst, time = time, l = l, totalreg = total_reg(), current_date = current_date)

    @app.route('/start', methods = ['GET'])
    def start():
        names, roll_no_lst, time, l = extract_attendance

        if 'face_recognition_model.pkl' not in os.listdir('static'):
            return render_template('frontend.html', names = names, roll_no = roll_no_lst, time = time, l = l, totalreg = total_reg(), current_date = current_date)

        ret = True
        cap = cv2.VideoCapture(0)
        while ret:
            ret, frame = cap.read()
            if len(extract_faces(frame)) > 0:
                (x, y, w, h) = extract_faces(frame)[0]
            cv2.rectangle(frame, (x, y), (x+w, y+h), (86, 32, 251), 1)
            cv2.rectangle(frame, (x, y), (x+w, y-40), (86, 32, 251), -1)
            face = cv2.resize(frame[y:y+h, x:x+w], (50, 50))
            identified_person = identify_face(face.reshape(1, -1))[0]
            add_attendance(identified_person)
            cv2.rectangle(frame, (x,y), (x+w, y+h), (0,0,255), 1)
            cv2.rectangle(frame,(x,y),(x+w,y+h),(50,50,255),2)
            cv2.rectangle(frame,(x,y-40),(x+w,y),(50,50,255),-1)
            cv2.putText(frame, f'{identified_person}', (x,y-15), cv2.FONT_HERSHEY_COMPLEX, 1, (255,255,255), 1)
            cv2.rectangle(frame, (x,y), (x+w, y+h), (50,50,255), 1)
            backgroundimg[162:162 + 480, 55:55 + 640] = frame
            cv2.imshow('Attendance', backgroundimg)
            if cv2.waitKey(1) == 27:
                break
    cap.release()
    cv2.destroyAllWindows()
    names, roll_no_lst, time, l = extract_attendance
    return render_template('frontend.html', names = names, roll_no = roll_no_lst, time = time, l = l, totalreg = total_reg(), current_date = current_date)

            
def add_user():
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

    names, roll_no_lst, time, l = extract_attendance
    return render_template('frontend.html', names = names, roll_no = roll_no_lst, time = time, l = l, totalreg = total_reg(), current_date = current_date)
    




def start_recognition():

    if 'face_recognition_model.pkl' not in os.listdir('static'):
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


if __name__ == "__main__":
    app.run(debug=True)


    
    

    
