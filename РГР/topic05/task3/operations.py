"""Тема 5. Завдання 3. Введення даних та вибір операції калькулятора."""

from math import isfinite

from . import functions


def read_operation(input_fn=input):
    return input_fn("Operation (+, -, *, /) or X to exit: ").strip().upper()


def read_numbers(input_fn=input):
    a = float(input_fn("First number: "))
    b = float(input_fn("Second number: "))
    return a, b


def calculate(a, b, operation):
    if operation not in functions.OPERATIONS:
        raise ValueError("Unknown operation")
    if not isfinite(a) or not isfinite(b):
        raise ValueError("Enter finite numbers")
    result = functions.OPERATIONS[operation](a, b)
    if not isfinite(result):
        raise ValueError("Result outside the numeric range")
    return result
