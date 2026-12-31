students = [
    {
        "name": "Bob",
        "surname": "Brown",
        "phone": "0631234567",
        "email": "bob@example.com",
    },
    {
        "name": "Emma",
        "surname": "Stone",
        "phone": "0631234567",
        "email": "emma@example.com",
    },
    {
        "name": "Jon",
        "surname": "Smith",
        "phone": "0631234567",
        "email": "jon@example.com",
    },
    {
        "name": "Zak",
        "surname": "Bell",
        "phone": "0631234567",
        "email": "zak@example.com",
    },
]

MENU = (
    "Student phone directory",
    "C - Add a student",
    "U - Edit a student",
    "D - Delete a student",
    "P - Print the directory",
    "X - Exit",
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


def main():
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
                print("Exit")
                break
            case _:
                print("Unknown action")


if __name__ == "__main__":
    main()
