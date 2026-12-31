"""Unit tests for the object-oriented student directory.

Run with: python -m unittest -v test_lab_03.py
The same tests can also be collected by pytest.
"""

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from CsvStorage import CsvStorage
from Student import Student
from StudentList import StudentList


class TestStudent(unittest.TestCase):
    def test_student_has_four_attributes(self):
        student = Student(" Bob ", " Brown ", " 0631234567 ", " bob@example.com ")
        self.assertEqual(student.name, "Bob")
        self.assertEqual(student.surname, "Brown")
        self.assertEqual(student.phone, "0631234567")
        self.assertEqual(student.email, "bob@example.com")
        self.assertEqual(student.to_dict()["phone"], "0631234567")


class TestStudentList(unittest.TestCase):
    def setUp(self):
        self.group = StudentList()
        self.group.add(Student("Bob", "Brown", "0631234567", "bob@example.com"))
        self.group.add(Student("Jon", "Smith", "0631234567", "jon@example.com"))

    def test_add_keeps_name_order_and_uses_objects(self):
        self.group.add(Student("Alex", "Green", "0501234567", "alex@example.com"))
        self.assertEqual([student.name for student in self.group.students], ["Alex", "Bob", "Jon"])
        self.assertTrue(all(isinstance(student, Student) for student in self.group.students))
        with self.assertRaises(TypeError):
            self.group.add({"name": "Zoe"})

    def test_delete_existing_and_missing_students(self):
        self.assertTrue(self.group.delete("Bob"))
        self.assertFalse(self.group.delete("Nobody"))
        self.assertEqual([student.name for student in self.group.students], ["Jon"])

    def test_update_name_reorders_student(self):
        replacement = Student("Adam", "Smith", "0505551234", "adam@example.com")
        self.assertTrue(self.group.update("Jon", replacement))
        self.assertEqual([student.name for student in self.group.students], ["Adam", "Bob"])
        self.assertEqual(self.group.students[0].phone, "0505551234")

    def test_update_missing_student_keeps_directory(self):
        replacement = Student("Zoe", "Grey", "0505551234", "zoe@example.com")
        self.assertFalse(self.group.update("Nobody", replacement))
        self.assertEqual([student.name for student in self.group.students], ["Bob", "Jon"])


class TestCsvStorage(unittest.TestCase):
    def test_load_four_fields_and_sort(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "students.csv"
            path.write_text(
                "name,surname,phone,email\n"
                "Zak,Bell,0330000000,zak@example.com\n"
                "Bob,Brown,0631234567,bob@example.com\n",
                encoding="utf-8",
            )
            group = CsvStorage(path).load()

        self.assertEqual([student.name for student in group.students], ["Bob", "Zak"])
        self.assertTrue(all(isinstance(student, Student) for student in group.students))
        self.assertEqual(group.students[0].phone, "0631234567")

    def test_load_two_column_example(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.csv"
            path.write_text("Name,Phone\nBob,0631234567\n", encoding="utf-8")
            group = CsvStorage(path).load()

        self.assertEqual(group.students[0].to_dict(), {
            "name": "Bob", "surname": "", "phone": "0631234567", "email": ""
        })

    def test_save_and_reload_unicode_student(self):
        group = StudentList()
        group.add(Student("Іван", "Петренко", "0501234567", "ivan@example.com"))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "students.csv"
            storage = CsvStorage(path)
            storage.save(group)
            with path.open(newline="", encoding="utf-8") as file:
                rows = list(csv.DictReader(file))
            loaded = storage.load()

        self.assertEqual(rows, [group.students[0].to_dict()])
        self.assertEqual(loaded.students[0].name, "Іван")

    def test_bad_header_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.csv"
            original = "surname,email\nBrown,bob@example.com\n"
            path.write_text(original, encoding="utf-8")
            with self.assertRaises(ValueError):
                CsvStorage(path).load()
            self.assertEqual(path.read_text(encoding="utf-8"), original)

    def test_failed_replace_preserves_previous_file(self):
        group = StudentList()
        group.add(Student("Adam", "Smith", "0505551234", "adam@example.com"))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "students.csv"
            original = "name,surname,phone,email\nBob,Brown,0631234567,bob@example.com\n"
            path.write_text(original, encoding="utf-8")
            with patch("CsvStorage.os.replace", side_effect=OSError("disk error")):
                with self.assertRaises(OSError):
                    CsvStorage(path).save(group)
            self.assertEqual(path.read_text(encoding="utf-8"), original)
            self.assertEqual([entry.name for entry in Path(directory).iterdir()], ["students.csv"])


class TestCommandLine(unittest.TestCase):
    def test_menu_changes_are_saved_to_csv(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "students.csv"
            path.write_text(
                "name,surname,phone,email\n"
                "Bob,Brown,0631234567,bob@example.com\n"
                "Jon,Smith,0631234567,jon@example.com\n",
                encoding="utf-8",
            )
            script = Path(__file__).with_name("lab_03.py")
            result = subprocess.run(
                [sys.executable, str(script), str(path)],
                input=(
                    "c\nAlex\nGreen\n0501234567\nalex@example.com\n"
                    "u\nJon\nAdam\nSmith\n0505551234\nadam@example.com\n"
                    "d\nBob\np\nx\n"
                ),
                text=True,
                capture_output=True,
                timeout=5,
            )
            loaded = CsvStorage(path).load()

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Directory saved. Exit", result.stdout)
        self.assertEqual([student.name for student in loaded.students], ["Adam", "Alex"])
        self.assertEqual(loaded.students[0].phone, "0505551234")


if __name__ == "__main__":
    unittest.main()
