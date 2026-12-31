"""Load and save a group phone directory as CSV."""

import csv
import os
import tempfile
from pathlib import Path

from Student import Student
from StudentList import StudentList


class CsvStorage:
    def __init__(self, file_name):
        self.file_name = Path(file_name)

    def load(self):
        """Return a sorted StudentList from the CSV file."""
        group = StudentList()
        with self.file_name.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file, strict=True)
            if reader.fieldnames is None:
                raise ValueError("The CSV file is empty or has no header")

            columns = {name.strip().lower(): name for name in reader.fieldnames}
            if len(columns) != len(reader.fieldnames) or set(columns) - set(Student.CSV_FIELDS):
                raise ValueError("Duplicate or unknown CSV column")
            if "name" not in columns or "phone" not in columns:
                raise ValueError("The CSV header must contain name and phone")

            for row_number, row in enumerate(reader, start=2):
                if None in row or any(value is None for value in row.values()):
                    raise ValueError(f"Invalid CSV row {row_number}")
                values = {
                    field: row[columns[field]] if field in columns else ""
                    for field in Student.CSV_FIELDS
                }
                group.add(Student(**values))

        return group

    def save(self, group):
        """Replace the CSV after the complete new content has been written."""
        temporary_name = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w",
                newline="",
                encoding="utf-8",
                dir=self.file_name.parent,
                prefix=self.file_name.name + ".",
                suffix=".tmp",
                delete=False,
            ) as file:
                temporary_name = file.name
                writer = csv.DictWriter(file, fieldnames=Student.CSV_FIELDS)
                writer.writeheader()
                writer.writerows(student.to_dict() for student in group.students)
            os.replace(temporary_name, self.file_name)
        finally:
            if temporary_name is not None and os.path.exists(temporary_name):
                os.unlink(temporary_name)
