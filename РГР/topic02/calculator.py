"""Тема 2. Арифметичні операції для калькуляторів."""

from math import isfinite


def check_numbers(a, b):
    if not isfinite(a) or not isfinite(b):
        raise ValueError("Enter finite numbers")


def checked(result):
    if not isfinite(result):
        raise ValueError("Result outside the numeric range")
    return result


def add(a, b):
    return checked(a + b)


def subtract(a, b):
    return checked(a - b)


def multiply(a, b):
    return checked(a * b)


def divide(a, b):
    return checked(a / b)
