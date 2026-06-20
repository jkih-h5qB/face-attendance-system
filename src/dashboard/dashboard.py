from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

DATABASE_PATH = "data/attendance/attendance.db"


def get_attendance():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            students.student_id,
            students.full_name,
            students.class_name,
            attendance.checkin_time
        FROM attendance
        JOIN students
        ON attendance.student_id = students.student_id
        ORDER BY attendance.checkin_time DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records


@app.route("/")
def home():
    records = get_attendance()
    return render_template("index.html", records=records)


if __name__ == "__main__":
    app.run(debug=True)