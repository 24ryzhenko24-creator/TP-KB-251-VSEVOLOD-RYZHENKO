"""Тема 2. Завдання 3. Калькулятор з конструкцією match."""

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from topic02.calculator import add, check_numbers, divide, multiply, subtract


def calculate_match(a, b, operation):
    check_numbers(a, b)
    match operation:
        case "+":
            return add(a, b)
        case "-":
            return subtract(a, b)
        case "*":
            return multiply(a, b)
        case "/":
            return divide(a, b)
        case _:
            raise ValueError("Unknown operation")


def main():
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        operation = input("Operation (+, -, *, /): ").strip()
        print("Result:", calculate_match(a, b, operation))
    except (ValueError, ArithmeticError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
