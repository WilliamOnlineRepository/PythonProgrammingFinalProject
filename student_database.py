
import sqlite3

# Connect to the database
connection = sqlite3.connect("students.db")
cursor = connection.cursor()

# Enable foreign keys
cursor.execute("PRAGMA foreign_keys = ON")

# Create Majors table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Majors (
    MajorID INTEGER PRIMARY KEY,
    MajorName TEXT NOT NULL
)
""")

# Create Students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Students (
    StudentID INTEGER PRIMARY KEY,
    Age INTEGER,
    GradeLevel TEXT,
    GPA REAL,
    MajorID INTEGER,
    CreditsEarned INTEGER,
    EnrollmentStatus TEXT,
    FOREIGN KEY (MajorID) REFERENCES Majors(MajorID)
)
""")

#Add available majors to database
majors = [
    (1, "Computer Science"),
    (2, "Business"),
    (3, "Biology"),
    (4, "Engineering"),
    (5, "Mathematics"),
    (6, "Psychology")
]

cursor.executemany("""
    INSERT OR IGNORE INTO Majors (MajorID, MajorName)
    VALUES (?, ?)
""", majors)

# Save database changes
connection.commit()

#Read information
def read_student():
    try:
        student_id = int(input("Enter student ID: "))

        cursor.execute("SELECT * FROM students WHERE StudentID = ?", (student_id,))

        student = cursor.fetchone()

        if student:
            print(student)
        else:
            print("Student not found")

    except ValueError:
        print("Please enter integers for student ID.")

def add_student():
        
        
    try:
        student_id = int(input("Enter student id: "))
        age = int(input("Enter age: "))
        grade_level = input("Enter grade level: ")
        gpa = float(input("Enter GPA: "))
        print("\nWhat is the student's major?")
        for major in majors:
            print(major[0], "-", major[1])

        major_id = int(input("Enter major ID: "))
        credits_earned = int(input("Enter credits earned: "))
        enrollment_status = input("Enter enrollment status: ")

        cursor.execute(("""
            INSERT INTO Students
            (StudentID, Age, GradeLevel, GPA, MajorID, CreditsEarned, EnrollmentStatus)
            Values (?, ?, ?, ?, ?, ?, ?)
        """), (student_id, age,grade_level, gpa, major_id, credits_earned, enrollment_status))

        connection.commit()

    except sqlite3.IntegrityError:
        print("Database error: Duplicate Student ID or invalid Major ID.")

        print("Student added")
    except ValueError:
        print("Input error. Please enter the correct datatype.")

def update_student():
    try:
        student_id = int(input("Enter student id: "))

        age = int(input("Enter age: "))
        grade_level = input("Enter grade level: ")
        gpa = float(input("Enter GPA: "))
        major_id = int(input("Enter major id: "))
        credits_earned = int(input("Enter credits earned: "))
        enrollment_status = input("Enter enrollment status: ")

        cursor.execute("""
            UPDATE Students
            SET age = ?, GradeLevel = ?, gpa = ?, majorId = ?, CreditsEarned = ?, enrollmentStatus = ?
            WHERE StudentID = ?
        """, (age, grade_level, gpa, major_id, credits_earned, enrollment_status, student_id))

        connection.commit()

        if cursor.rowcount > 0:
            print("Student updated successfully")
        else:
            print("Student not updated")
    except ValueError:
        print("Input error. Please enter the correct datatype.")

def delete_student():
    try:
        student_id = int(input("Enter student id: "))

        cursor.execute("SELECT * FROM students WHERE StudentID = ?", (student_id,))

        student = cursor.fetchone()

        if student:
            cursor.execute("DELETE FROM students WHERE StudentID = ?", (student_id,))

            connection.commit()
            print("Student deleted")
        else:
            print("Student not found")
    except ValueError:
        print("Please enter integers for student ID.")

def display_all_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if rows:
        for row in cursor.execute('SELECT * FROM students'):
            print(row)
    else:
        print("No students in table")

# Main menu
choice = ""

while choice != "6":

    print("\n==============================")
    print("       STUDENT DATABASE")
    print("==============================")
    print("1. Add Student")
    print("2. Search for Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Exit")
    print("==============================")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        read_student()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        display_all_students()

    elif choice == "6":
        print("Closing Student Database...")

    else:
        print("Invalid choice. Please try again.")

# Close database connection
connection.close()
