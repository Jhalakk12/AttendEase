import cv2
from database import DatabaseManager
from recognition import recognize_faces

def main():
    db_path = '/home/jhalak/project1/Face_recognition/attendance.db'
    excel_path = '/home/jhalak/project1/Face_recognition/attendance.xlsx'
    db_manager = DatabaseManager(db_path)

    video_capture = cv2.VideoCapture(0)

    known_face_encodings = []  # Load your known face encodings
    known_face_names = []      # Load the corresponding names

    # Load known faces (this is just a placeholder, you'll need actual face data)
    # known_face_encodings, known_face_names = load_known_faces()

    while True:
        if not recognize_faces(video_capture, known_face_encodings, known_face_names, db_manager):
            break

    video_capture.release()
    cv2.destroyAllWindows()

    
    db_manager.export_to_excel(excel_path)
    db_manager.close_connection()

if __name__ == '__main__':
    main()

