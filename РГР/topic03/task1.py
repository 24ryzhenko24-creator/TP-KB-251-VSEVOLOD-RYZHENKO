"""Тема 3. Завдання 1. Калькулятор з постійними запитами."""

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from topic02.task3 import calculate_match


def calculator_loop(input_fn=input, print_fn=print):
    while True:
        operation = input_fn("Operation (+, -, *, /) or X to exit: ").strip().upper()
        if operation == "X":
            print_fn("Calculator closed")
            return
        if operation not in ("+", "-", "*", "/"):
            print_fn("Unknown operation")
            continue

        try:
            a = float(input_fn("First number: "))
            b = float(input_fn("Second number: "))
            print_fn("Result:", calculate_match(a, b, operation))
        except (ValueError, ZeroDivisionError) as error:
            print_fn("Error:", error)


if __name__ == "__main__":
    calculator_loop()
