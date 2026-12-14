"""Tests for the Student Management System. Run: python -m unittest -v"""
import os
import tempfile
import unittest

import database
import student_service


class TestStudent(unittest.TestCase):
    def setUp(self):
        # Use a temporary database so your real students are not touched
        self.folder = tempfile.TemporaryDirectory()
        self.old_name = database.DB_NAME
        database.DB_NAME = os.path.join(self.folder.name, "test.db")
        database.create_table()
        student_service.add_student("1", "Asha", "20", "BCA")

    def tearDown(self):
        database.DB_NAME = self.old_name
        self.folder.cleanup()

    def test_add_student(self):
        self.assertEqual(student_service.get_student("1"), ("1", "Asha", "20", "BCA"))

    def test_duplicate_roll(self):
        message = student_service.add_student("1", "Ravi", "21", "BBA")
        self.assertEqual(message, "This roll number already exists.")

    def test_wrong_age(self):
        for age in ["abc", "2", "101", "-5"]:
            message = student_service.add_student("2", "Ravi", age, "BBA")
            self.assertEqual(message, "Age must be a number from 3 to 100.")
        self.assertIsNone(student_service.get_student("2"))

    def test_update_student(self):
        student_service.update_student("1", "Asha", "21", "MCA")
        self.assertEqual(student_service.get_student("1"), ("1", "Asha", "21", "MCA"))

    def test_delete_student(self):
        student_service.delete_student("1")
        self.assertIsNone(student_service.get_student("1"))

    def test_missing_student(self):
        self.assertEqual(student_service.delete_student("9"), "Student not found.")


if __name__ == "__main__":
    unittest.main()