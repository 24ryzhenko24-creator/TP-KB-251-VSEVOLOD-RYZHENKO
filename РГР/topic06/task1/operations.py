"""Тема 6. Завдання 1. Введення даних та вибір арифметичної функції."""

from math import isfinite

from . import functions


OPERATIONS = {
    "+": functions.add,
    "-": functions.subtract,
    "*": functions.multiply,
    "/": functions.divide,
}


def read_operation(input_fn=input):
    return input_fn("Operation (+, -, *, /) or X to exit: ").strip().upper()


def read_raw_numbers(input_fn=input):
    """Return the text as entered, so that invalid input is logged too."""
    return input_fn("First number: "), input_fn("Second number: ")


def calculate(a, b, operation):
    if operation not in OPERATIONS:
        raise ValueError("Unknown operation")
    if not isfinite(a) or not isfinite(b):
        raise ValueError("Enter finite numbers")
    result = OPERATIONS[operation](a, b)
    if not isfinite(result):
        raise ValueError("Result outside the numeric range")
    return result
