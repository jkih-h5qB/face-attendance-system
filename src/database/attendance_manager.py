import sqlite3
from datetime import datetime

DATABASE_PATH = "data/attendance/attendance.db"


def mark_attendance(student_id):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
        SELECT * FROM attendance
        WHERE student_id = ?
        AND DATE(checkin_time) = ?
    """, (student_id, today))

    record = cursor.fetchone()

    if record:
        print(f"{student_id} has already checked in today")
        conn.close()
        return

    checkin_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO attendance(student_id, checkin_time)
        VALUES (?, ?)
    """, (student_id, checkin_time))

    conn.commit()
    conn.close()

    print(f"Attendance recorded: {student_id}")


if __name__ == "__main__":
    mark_attendance("6640259116")