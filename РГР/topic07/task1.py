"""Тема 7. Завдання 1. Приклади методів __init__ та __str__."""


class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return f"{self.title}, {self.pages} pages"


def main():
    book = Book("Python Basics", 635)
    print("Title:", book.title)
    print("Pages:", book.pages)
    print("Object:", book)


if __name__ == "__main__":
    main()
