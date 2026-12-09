
"""Functions to manage student records."""

from database import get_connection


def add_student():
    name = input("Enter student name: ").strip()
    email = input("Enter email: ").strip()
    course = input("Enter course: ").strip()

    if not name or not email or not course:
        print("All fields are required.")
        return

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)",
            (name, email, course)
        )
        connection.commit()
        print("Student added successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()


def list_students():
    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

        if not students:
            print("No students found.")
        else:
            print("\nID | Name | Email | Course")
            for student in students:
                print(student)

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()


def update_student():
    student_id = input("Enter student ID: ").strip()
    if not student_id.isdigit():
        print("Invalid student ID.")
        return

    name = input("Enter new name: ").strip()
    email = input("Enter new email: ").strip()
    course = input("Enter new course: ").strip()

    if not name or not email or not course:
        print("All fields are required.")
        return

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE students SET name=%s, email=%s, course=%s WHERE id=%s",
            (name, email, course, int(student_id))
        )
        connection.commit()

        if cursor.rowcount:
            print("Student updated successfully!")
        else:
            print("Student ID not found.")

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()


def delete_student():
    student_id = input("Enter student ID: ").strip()
    if not student_id.isdigit():
        print("Invalid student ID.")
        return

    connection = get_connection()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM students WHERE id=%s",
            (int(student_id),)
        )
        connection.commit()

        if cursor.rowcount:
            print("Student deleted successfully!")
        else:
            print("Student ID not found.")

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()
