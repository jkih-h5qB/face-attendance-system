import cv2
import os

cap = cv2.VideoCapture(0)

# 🔥 ชื่อไฟล์เดิมที่ต้องการแทน
save_path = "dataset/boss.jpg"

print("กด S = ถ่ายทับรูปเดิม / Q = ออก")

while True:
    ret, frame = cap.read()
    cv2.imshow("Camera", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):
        cv2.imwrite(save_path, frame)
        print("📸 ถ่ายทับรูปเดิมแล้ว:", save_path)

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()