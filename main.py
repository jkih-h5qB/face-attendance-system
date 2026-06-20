import face_recognition
import cv2
import numpy as np
import pickle

# โหลดข้อมูลใบหน้า
print("[INFO] Loading encodings...")
data = pickle.loads(open("encodings.pickle", "rb").read())

video = cv2.VideoCapture(0)

while True:
    ret, frame = video.read()
    if not ret:
        break

    # แปลงสี
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # หาตำแหน่งใบหน้า
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    face_names = []

    for encoding in face_encodings:

        matches = face_recognition.compare_faces(
            data["encodings"],
            encoding,
            tolerance=0.45
        )

        face_distances = face_recognition.face_distance(
            data["encodings"],
            encoding
        )

        name = "Unknown"

        if len(face_distances) > 0:
            best_match_index = np.argmin(face_distances)

            if matches[best_match_index]:
                name = data["names"][best_match_index]

        face_names.append(name)

    # วาดกรอบ + ชื่อ
    for (top, right, bottom, left), name in zip(face_locations, face_names):
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(frame, name, (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("Face Recognition", frame)

    # ปิดกล้อง
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()