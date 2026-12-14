"""Rules of the system: checks the data before it reaches the database."""
import database


def check_age(age):
    """Return an error message if the age is wrong, otherwise None."""
    if not age.isdecimal() or not 3 <= int(age) <= 100:
        return "Age must be a number from 3 to 100."
    return None


def add_student(roll, name, age, course):
    """Add a student. Return a message saying what happened."""
    if database.get_student(roll):
        return "This roll number already exists."
    error = check_age(age)
    if error:
        return error
    database.add_student(roll, name, age, course)
    return "Student added."


def get_all_students():
    return database.get_all_students()


def get_student(roll):
    return database.get_student(roll)


def update_student(roll, name, age, course):
    if not database.get_student(roll):
        return "Student not found."
    error = check_age(age)
    if error:
        return error
    database.update_student(roll, name, age, course)
    return "Student updated."


def delete_student(roll):
    if not database.get_student(roll):
        return "Student not found."
    database.delete_student(roll)
    return "Student deleted."