"""Student actions: add, view, search, update and delete."""
import student_service


def ask(message):
    """Keep asking until the user types something."""
    while True:
        value = input(message).strip()
        if value:
            return value
        print("This cannot be empty.")


def show(student):
    roll, name, age, course = student
    print(f"Roll: {roll} | Name: {name} | Age: {age} | Course: {course}")


def add_student():
    roll = ask("Roll number: ")
    name = ask("Name: ")
    age = ask("Age: ")
    course = ask("Course: ")
    print(student_service.add_student(roll, name, age, course))


def view_students():
    students = student_service.get_all_students()
    if not students:
        print("No students found.")
        return
    for student in students:
        show(student)


def search_student():
    student = student_service.get_student(ask("Roll number to search: "))
    if student:
        show(student)
    else:
        print("Student not found.")


def update_student():
    student = student_service.get_student(ask("Roll number to update: "))
    if not student:
        print("Student not found.")
        return
    roll, name, age, course = student
    print("Press Enter to keep the old value.")
    name = input(f"New name ({name}): ").strip() or name
    age = input(f"New age ({age}): ").strip() or age
    course = input(f"New course ({course}): ").strip() or course
    print(student_service.update_student(roll, name, age, course))


def delete_student():
    roll = ask("Roll number to delete: ")
    print(student_service.delete_student(roll))