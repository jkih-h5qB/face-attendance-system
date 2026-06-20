import face_recognition
import os
import pickle

DATASET_PATH = "dataset"
ENCODINGS_FILE = "encodings.pickle"

known_encodings = []
known_names = []

print("[INFO] Loading images...")

for file in os.listdir(DATASET_PATH):
    path = os.path.join(DATASET_PATH, file)

    # ชื่อคน = ชื่อไฟล์ (ไม่เอานามสกุล)
    name = os.path.splitext(file)[0]

    image = face_recognition.load_image_file(path)
    encodings = face_recognition.face_encodings(image)

    if len(encodings) > 0:
        known_encodings.append(encodings[0])
        known_names.append(name)
        print(f"[OK] Encoded: {name}")
    else:
        print(f"[SKIP] No face found in {file}")

data = {
    "encodings": known_encodings,
    "names": known_names
}

with open(ENCODINGS_FILE, "wb") as f:
    f.write(pickle.dumps(data))

print("[DONE] Encodings saved!")