"""Тема 1. Завдання 2. Методи рядків."""


def string_methods(text):
    return {
        "strip": text.strip(),
        "capitalize": text.capitalize(),
        "title": text.title(),
        "upper": text.upper(),
        "lower": text.lower(),
    }


def main():
    text = input("Enter text: ")
    for method, result in string_methods(text).items():
        print(f"{method}(): {result!r}")


if __name__ == "__main__":
    main()
