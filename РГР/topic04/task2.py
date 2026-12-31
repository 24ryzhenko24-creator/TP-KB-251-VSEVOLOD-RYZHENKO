"""Тема 4. Завдання 2. Обробка ділення на нуль."""

from math import isfinite

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from topic02.calculator import add, multiply, subtract
from topic04.task1 import calculator_loop


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError as error:
        raise ValueError("Division by zero is not allowed") from error


def calculate(a, b, operation):
    operations = {"+": add, "-": subtract, "*": multiply, "/": divide}
    if operation not in operations:
        raise ValueError("Unknown operation")
    if not isfinite(a) or not isfinite(b):
        raise ValueError("Enter finite numbers")
    result = operations[operation](a, b)
    if not isfinite(result):
        raise ValueError("Result outside the numeric range")
    return result


def main():
    calculator_loop(calculate)


if __name__ == "__main__":
    main()
