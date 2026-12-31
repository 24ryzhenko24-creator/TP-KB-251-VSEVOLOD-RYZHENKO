"""Тема 7. Завдання 2. Клас Student та сортування його об'єктів."""


class Student:
    def __init__(self, name, age):
        self.name = name.strip()
        if not self.name:
            raise ValueError("Name is required")
        if not str(age).strip().isdecimal():
            raise ValueError("Age must be a nonnegative integer")
        self.age = int(age)

    def __str__(self):
        return f"{self.name}, age {self.age}"


def sort_students(students):
    return sorted(students, key=lambda student: student.name)


def main():
    students = [Student("Jon", 20), Student("Zak", 19), Student("Bob", 21)]
    for student in sort_students(students):
        print(student)


if __name__ == "__main__":
    main()
