"""Unit tests for the student phone directory.

Run with: python -m unittest -v test_lab_02.py
Pytest can run this file as well: pytest test_lab_02.py
"""

import csv
import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import lab_02


class TestStudentDirectory(unittest.TestCase):
    def setUp(self):
        self.previous_students = lab_02.students
        lab_02.students = []

    def tearDown(self):
        lab_02.students = self.previous_students

    def test_load_students_sorts_four_fields(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "students.csv"
            path.write_text(
                "name,surname,phone,email\n"
                "Zak,Bell,0330000000,zak@example.com\n"
                "Bob,Brown,0631234567,bob@example.com\n",
                encoding="utf-8",
            )
            result = lab_02.loadStudents(path)

        self.assertEqual([student["name"] for student in result], ["Bob", "Zak"])
        self.assertEqual(result[0]["phone"], "0631234567")
        self.assertEqual(result[0]["email"], "bob@example.com")

    def test_load_two_column_example(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.csv"
            path.write_text("Name,Phone\nBob,0631234567\n", encoding="utf-8")
            result = lab_02.loadStudents(path)

        self.assertEqual(
            result,
            [{"name": "Bob", "surname": "", "phone": "0631234567", "email": ""}],
        )

    def test_add_student_keeps_name_order(self):
        lab_02.students = [
            {"name": "Bob", "surname": "Brown", "phone": "0631234567", "email": "bob@example.com"},
            {"name": "Zak", "surname": "Bell", "phone": "0330000000", "email": "zak@example.com"},
        ]
        with patch("builtins.input", side_effect=["Alex", "Green", "0501234567", "alex@example.com"]):
            with redirect_stdout(io.StringIO()):
                lab_02.addNewElement()

        self.assertEqual([student["name"] for student in lab_02.students], ["Alex", "Bob", "Zak"])

    def test_delete_student(self):
        lab_02.students = [
            {"name": "Bob", "surname": "Brown", "phone": "0631234567", "email": "bob@example.com"}
        ]
        with patch("builtins.input", return_value="Bob"):
            with redirect_stdout(io.StringIO()):
                lab_02.deleteElement()

        self.assertEqual(lab_02.students, [])

    def test_update_name_reorders_student(self):
        lab_02.students = [
            {"name": "Bob", "surname": "Brown", "phone": "0631234567", "email": "bob@example.com"},
            {"name": "Jon", "surname": "Smith", "phone": "0631234567", "email": "jon@example.com"},
        ]
        answers = ["Jon", "Adam", "Smith", "0505551234", "adam@example.com"]
        with patch("builtins.input", side_effect=answers):
            with redirect_stdout(io.StringIO()):
                lab_02.updateElement()

        self.assertEqual([student["name"] for student in lab_02.students], ["Adam", "Bob"])
        self.assertEqual(lab_02.students[0]["phone"], "0505551234")

    def test_save_and_reload_students(self):
        lab_02.students = [
            {"name": "Іван", "surname": "Петренко", "phone": "0501234567", "email": "ivan@example.com"}
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "students.csv"
            lab_02.saveStudents(path)
            with path.open(newline="", encoding="utf-8") as file:
                rows = list(csv.DictReader(file))
            reloaded = lab_02.loadStudents(path)

        self.assertEqual(rows, lab_02.students)
        self.assertEqual(reloaded, lab_02.students)

    def test_command_line_changes_survive_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "students.csv"
            path.write_text(
                "name,surname,phone,email\n"
                "Bob,Brown,0631234567,bob@example.com\n"
                "Jon,Smith,0631234567,jon@example.com\n",
                encoding="utf-8",
            )
            result = subprocess.run(
                [sys.executable, str(Path(lab_02.__file__)), str(path)],
                input="u\nJon\nAdam\nSmith\n0505551234\nadam@example.com\nx\n",
                text=True,
                capture_output=True,
                timeout=5,
            )
            reloaded = lab_02.loadStudents(path)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Directory saved. Exit", result.stdout)
        self.assertEqual([student["name"] for student in reloaded], ["Adam", "Bob"])
        self.assertEqual(reloaded[0]["phone"], "0505551234")

    def test_invalid_csv_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.csv"
            original = "surname,email\nBrown,bob@example.com\n"
            path.write_text(original, encoding="utf-8")
            with redirect_stdout(io.StringIO()) as output:
                status = lab_02.main(path)
            contents = path.read_text(encoding="utf-8")

        self.assertEqual(status, 1)
        self.assertIn("Cannot load directory", output.getvalue())
        self.assertEqual(contents, original)


if __name__ == "__main__":
    unittest.main()
