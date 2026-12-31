"""Тема 2. Завдання 2. Калькулятор з конструкцією if else."""

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from topic02.calculator import add, check_numbers, divide, multiply, subtract


def calculate_if(a, b, operation):
    check_numbers(a, b)
    if operation == "+":
        return add(a, b)
    elif operation == "-":
        return subtract(a, b)
    elif operation == "*":
        return multiply(a, b)
    elif operation == "/":
        return divide(a, b)
    raise ValueError("Unknown operation")


def main():
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        operation = input("Operation (+, -, *, /): ").strip()
        print("Result:", calculate_if(a, b, operation))
    except (ValueError, ArithmeticError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
