"""Console menu for the object-oriented student phone directory."""

import csv
import sys

from CsvStorage import CsvStorage
from Student import Student


MENU = (
    "Student phone directory",
    "C - Add a student",
    "U - Edit a student",
    "D - Delete a student",
    "P - Print the directory",
    "X - Save and exit",
)


def read_student():
    while True:
        name = input("Enter student name: ")
        surname = input("Enter student surname: ")
        phone = input("Enter student phone: ")
        email = input("Enter student email: ")
        try:
            return Student(name, surname, phone, email)
        except ValueError as error:
            print(error)


def select_student(group):
    name = input("Enter the current student name: ").strip()
    matches = group.find_all(name)
    if not matches:
        return None
    if len(matches) == 1:
        return matches[0]
    for number, person in enumerate(matches, 1):
        print(number, person.surname, person.phone, person.email)
    answer = input("Choose record number or Enter to cancel: ").strip()
    for number, person in enumerate(matches, 1):
        if answer == str(number):
            return person
    return None


def print_students(group):
    if not group.students:
        print("The directory is empty")
        return

    print("Name and surname | Phone | Email")
    for student in group.students:
        print(f"{student.name} {student.surname} | {student.phone} | {student.email}")


def main(file_name):
    storage = CsvStorage(file_name)
    try:
        group = storage.load()
    except (OSError, ValueError, csv.Error) as error:
        print(f"Cannot load directory: {error}")
        return 1

    while True:
        print()
        print("\n".join(MENU))
        choice = input("Choose an action: ").strip().upper()

        match choice:
            case "C":
                group.add(read_student())
                print("New element has been added")
                print_students(group)
            case "U" | "D":
                selected = select_student(group)
                if selected is None:
                    print("Student was not found or selection cancelled")
                elif choice == "U":
                    group.update(selected, read_student())
                    print("Student has been updated")
                else:
                    group.delete(selected)
                    print("Student has been deleted")
            case "P":
                print_students(group)
            case "X":
                try:
                    storage.save(group)
                except OSError as error:
                    print(f"Cannot save directory: {error}")
                    continue
                print("Directory saved. Exit")
                return 0
            case _:
                print("Unknown action")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python lab_03.py students.csv")
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1]))
