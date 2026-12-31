"""Тема 6. Завдання 2. Сортування словників за ім'ям і оцінкою."""


STUDENTS = [
    {"name": "Jon", "grade": 80},
    {"name": "Zak", "grade": 50},
    {"name": "Bob", "grade": 60},
]


def sort_students(students):
    by_name = sorted(students, key=lambda student: student["name"])
    by_grade = sorted(students, key=lambda student: student["grade"])
    return by_name, by_grade


def main():
    by_name, by_grade = sort_students(STUDENTS)
    print("By name:", by_name)
    print("By grade:", by_grade)


if __name__ == "__main__":
    main()
