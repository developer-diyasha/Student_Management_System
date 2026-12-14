"""All database work for the Student Management System (SQLite)."""
import sqlite3

DB_NAME = "students.db"


def run(query, values=()):
    """Run one query, save the change and return any rows found."""
    connection = sqlite3.connect(DB_NAME)
    try:
        with connection:
            return connection.execute(query, values).fetchall()
    finally:
        connection.close()


def create_table():
    run("""
        CREATE TABLE IF NOT EXISTS students (
            roll   TEXT PRIMARY KEY,
            name   TEXT NOT NULL,
            age    TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)


def add_student(roll, name, age, course):
    run("INSERT INTO students VALUES (?, ?, ?, ?)", (roll, name, age, course))


def get_all_students():
    return run("SELECT roll, name, age, course FROM students ORDER BY roll")


def get_student(roll):
    """Return (roll, name, age, course), or None if not found."""
    rows = run("SELECT roll, name, age, course FROM students WHERE roll = ?", (roll,))
    return rows[0] if rows else None


def update_student(roll, name, age, course):
    run("UPDATE students SET name = ?, age = ?, course = ? WHERE roll = ?",
        (name, age, course, roll))


def delete_student(roll):
    run("DELETE FROM students WHERE roll = ?", (roll,))