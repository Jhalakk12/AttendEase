import cv2
import numpy as np
import face_recognition
import os
from PIL import Image
path = "/home/vanshika/webootcamp/project1/Face_recognition/Attendance_Images"
images = []
class_names = []
mylist = os.listdir(path)
print(mylist)
for cls in mylist:
    current_img = cv2.imread(f'{path}/{cls}')
    img = current_img.convert('RGB')
    images.append(img)
    class_names.append(os.path.splitext(cls)[0])

print(class_names)

def find_encodings(images):
    encode_list = []
    for img in images:
        pil_img = 
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encode = face_recognition.face_encodings(img)[0]
        encode_list.append(encode)
    return encode_list

known_encode_list = find_encodings(images)
print("Encoding Completed")

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    imgS = cv2.resize(img,(0,0),None,0.25,0.25)
    faces_current_frame = face_recognition.face_locations(imgS)
    encode_current_frame = face_recognition.face_encodings(imgS,faces_current_frame)
     
    for encode_face, fac_loc in zip(encode_current_frame, faces_current_frame):
        matches = face_recognition.compare_faces(known_encode_list, encode_face)
        face_dis = face_recognition.face_distance(known_encode_list, encode_face)
        print(face_dis)


'''
test = face_recognition.load_image_file('img_test.jpg')
imgtest = cv2.cvtcolor(imgtest,cv2.COLOR_BRG2RGB)
imgtest1 = face_recognition.load_image_file('img_test1.jpg')
imgtest1 = cv2.cvtcolor(imgtest1,cv2.COLOR_BRG2RGB)  

cv2.imshow('Divya',imgtest)
cv2.imshow('Divya_test',imgtest)
cv2.waitkey(0)'''

''' '''
