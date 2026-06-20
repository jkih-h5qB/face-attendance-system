import cv2
import os

student_id = input("Student ID: ")

save_dir = f"data/dataset/{student_id}"
os.makedirs(save_dir, exist_ok=True)

cap = cv2.VideoCapture(0)

count = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    cv2.imshow("Register Face", frame)

    if count < 50:
        filename = os.path.join(save_dir, f"{count}.jpg")
        cv2.imwrite(filename, frame)
        count += 1

    if count >= 50:
        break

    if cv2.waitKey(100) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

print(f"Saved {count} images")