"""Тема 4. Завдання 1. Введення даних з обробкою помилок."""

from math import isfinite

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from topic02.task3 import calculate_match


def read_number(prompt, input_fn=input, print_fn=print):
    while True:
        try:
            number = float(input_fn(prompt))
            if isfinite(number):
                return number
            print_fn("Enter a valid number")
        except ValueError:
            print_fn("Enter a valid number")


def calculator_loop(calculate=calculate_match, input_fn=input, print_fn=print):
    while True:
        operation = input_fn("Operation (+, -, *, /) or X to exit: ").strip().upper()
        if operation == "X":
            print_fn("Calculator closed")
            return
        if operation not in ("+", "-", "*", "/"):
            print_fn("Unknown operation")
            continue

        a = read_number("First number: ", input_fn, print_fn)
        b = read_number("Second number: ", input_fn, print_fn)
        try:
            print_fn("Result:", calculate(a, b, operation))
        except (ValueError, ZeroDivisionError) as error:
            print_fn("Error:", error)


if __name__ == "__main__":
    calculator_loop()
