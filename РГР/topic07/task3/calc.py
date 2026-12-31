"""Тема 7. Завдання 3. Запуск калькулятора на класах."""

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from topic07.task3.calculator import Calculator
from topic07.task3.operations import run_calculator


def main(input_fn=input, print_fn=print):
    run_calculator(Calculator(), input_fn, print_fn)


if __name__ == "__main__":
    main()
