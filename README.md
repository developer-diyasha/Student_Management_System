# Student Management System

A console app written in Python to manage student records using SQLite.

## Features
- Add, view, search, update and delete students
- Age check and no duplicate roll numbers
- Report: total students, average age and students per course

## Requirements
Python 3. No external packages are needed.

## How to run
```bash
python main.py
```
On Mac or Linux, use `python3`.

## How to test
```bash
python -m unittest -v
```

## Project files
| File | Purpose |
|---|---|
| `main.py` | Menu |
| `student.py` | Takes input and shows results |
| `student_service.py` | Rules and checks |
| `database.py` | SQLite storage |
| `reports.py` | Summary report |
| `test_student.py` | Tests |

The `students.db` file is created automatically when the app starts.