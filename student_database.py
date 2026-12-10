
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

# Save database changes
connection.commit()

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
        print("Add Student selected.")

    elif choice == "2":
        print("Search for Student selected.")

    elif choice == "3":
        print("Update Student selected.")

    elif choice == "4":
        print("Delete Student selected.")

    elif choice == "5":
        print("Display All Students selected.")

    elif choice == "6":
        print("Closing Student Database...")

    else:
        print("Invalid choice. Please try again.")

# Close database connection
connection.close()
