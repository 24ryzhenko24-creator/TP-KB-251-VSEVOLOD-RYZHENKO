"""Тема 1. Завдання 1. Обернення рядка."""


def reverse_text(text):
    return text[::-1]


def main():
    text = input("Enter text: ")
    print("Reversed:", reverse_text(text))


if __name__ == "__main__":
    main()
