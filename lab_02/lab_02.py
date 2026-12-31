"""Lab 2: a student phone directory saved in a CSV file.

The directory stays sorted by name. Each student is a dictionary with four
fields, and the menu options are stored in a tuple.
"""

import csv
import os
import sys
import tempfile
from pathlib import Path


students = []
FIELDS = ("name", "surname", "phone", "email")

MENU = (
    "Student phone directory",
    "C - Add a student",
    "U - Edit a student",
    "D - Delete a student",
    "P - Print the directory",
    "X - Save and exit",
)


def printAllList():
    """Show each student in the current order of the directory."""
    if not students:
        print("The directory is empty")
        return

    print("Name and surname | Phone | Email")
    for student in students:
        print(
            f"{student['name']} {student['surname']} | "
            f"{student['phone']} | {student['email']}"
        )


def required(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field is required")


def readStudent():
    """Read the four fields used by both the add and edit commands."""
    name = required("Enter student name: ")
    surname = input("Enter student surname: ").strip()
    # Keep phone numbers as text so their leading zeroes are preserved.
    phone = required("Enter student phone: ")
    email = input("Enter student email: ").strip()
    return {
        "name": name,
        "surname": surname,
        "phone": phone,
        "email": email,
    }


def insertStudent(student):
    """Insert before the first record with a later name."""
    position = 0
    for other in students:
        if student["name"].casefold() < other["name"].casefold():
            break
        position += 1
    students.insert(position, student)


def findStudentIndex(name):
    matches = [i for i, student in enumerate(students)
               if student["name"].casefold() == name.casefold()]
    if not matches:
        return None
    if len(matches) == 1:
        return matches[0]
    for number, index in enumerate(matches, 1):
        person = students[index]
        print(number, person["surname"], person["phone"], person["email"])
    answer = input("Choose record number or Enter to cancel: ").strip()
    for number, index in enumerate(matches, 1):
        if answer == str(number):
            return index
    return None


def loadStudents(file_name):
    """Read a CSV file and return its students sorted by name.

    The two-column Name,Phone example from the instructions is accepted too.
    Missing surname and email values become empty strings.
    """
    with open(file_name, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, strict=True)
        if reader.fieldnames is None:
            raise ValueError("The CSV file is empty or has no header")

        columns = {name.strip().lower(): name for name in reader.fieldnames}
        if len(columns) != len(reader.fieldnames) or set(columns) - set(FIELDS):
            raise ValueError("Duplicate or unknown CSV column")
        if "name" not in columns or "phone" not in columns:
            raise ValueError("The CSV header must contain name and phone")

        loaded = []
        for row_number, row in enumerate(reader, start=2):
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"Invalid CSV row {row_number}")
            student = {
                field: row[columns[field]].strip() if field in columns else ""
                for field in FIELDS
            }
            if not student["name"] or not student["phone"]:
                raise ValueError(f"Missing name or phone in row {row_number}")
            loaded.append(student)

    loaded.sort(key=lambda student: student["name"].casefold())
    return loaded


def saveStudents(file_name):
    """Write the directory to CSV before the program exits."""
    destination = Path(file_name)
    temporary_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            newline="",
            encoding="utf-8",
            dir=destination.parent,
            prefix=destination.name + ".",
            suffix=".tmp",
            delete=False,
        ) as file:
            temporary_name = file.name
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(students)
        os.replace(temporary_name, destination)
    finally:
        if temporary_name is not None and os.path.exists(temporary_name):
            os.unlink(temporary_name)


def addNewElement():
    student = readStudent()
    insertStudent(student)
    print("New element has been added")


def deleteElement():
    name = input("Enter the student name to delete: ").strip()
    index = findStudentIndex(name)
    if index is None:
        print("Student was not found or selection cancelled")
        return

    del students[index]
    print("Student has been deleted")


def updateElement():
    name = input("Enter the current student name: ").strip()
    index = findStudentIndex(name)
    if index is None:
        print("Student was not found or selection cancelled")
        return

    # Read the replacement before changing the directory.
    updated_student = readStudent()
    del students[index]
    # The new name can belong at a different position in the list.
    insertStudent(updated_student)
    print("Student has been updated")


def main(file_name):
    try:
        students[:] = loadStudents(file_name)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Cannot load directory: {error}")
        return 1

    while True:
        print()
        print("\n".join(MENU))
        choice = input("Choose an action: ").strip().upper()

        match choice:
            case "C":
                addNewElement()
                printAllList()
            case "U":
                updateElement()
            case "D":
                deleteElement()
            case "P":
                printAllList()
            case "X":
                try:
                    saveStudents(file_name)
                except OSError as error:
                    print(f"Cannot save directory: {error}")
                    continue
                print("Directory saved. Exit")
                return 0
            case _:
                print("Unknown action")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python lab_02.py students.csv")
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1]))
