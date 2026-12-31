"""Тема 5. Завдання 3. Калькулятор, зібраний із двох власних модулів."""

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from topic05.task3 import functions, operations


def main(input_fn=input, print_fn=print):
    while True:
        operation = operations.read_operation(input_fn)
        if operation == "X":
            print_fn("Calculator closed")
            return
        if operation not in functions.OPERATIONS:
            print_fn("Unknown operation")
            continue
        try:
            a, b = operations.read_numbers(input_fn)
            print_fn("Result:", operations.calculate(a, b, operation))
        except ValueError as error:
            print_fn("Error:", error)


if __name__ == "__main__":
    main()
