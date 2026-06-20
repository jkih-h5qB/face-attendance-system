import sqlite3

DATABASE_PATH = "data/attendance/attendance.db"


def create_database():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        student_id TEXT PRIMARY KEY,
        full_name TEXT NOT NULL,
        class_name TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT,
        checkin_time TEXT,
        FOREIGN KEY(student_id)
        REFERENCES students(student_id)
    )
    """)

    conn.commit()
    conn.close()

    print("Database created successfully")


def add_student(student_id, full_name, class_name):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students(student_id, full_name, class_name)
        VALUES (?, ?, ?)
    """, (student_id, full_name, class_name))

    conn.commit()
    conn.close()

    print("Student added successfully")


def get_students():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return students


def get_attendance():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attendance")

    records = cursor.fetchall()

    conn.close()

    return records


if __name__ == "__main__":
    create_database()

    try:
        add_student(
            "6640259116",
            "Thammaporn",
            "MIT4"
        )
    except sqlite3.IntegrityError:
        print("Student already exists")

    print(get_students())
    print(get_attendance())