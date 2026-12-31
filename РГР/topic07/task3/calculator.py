"""Тема 7. Завдання 3. Арифметика у методах класу Calculator."""

from math import isfinite


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Division by zero is not allowed")
        return a / b

    def calculate(self, a, b, operation):
        operations = {
            "+": self.add,
            "-": self.subtract,
            "*": self.multiply,
            "/": self.divide,
        }
        if operation not in operations:
            raise ValueError("Unknown operation")
        if not isfinite(a) or not isfinite(b):
            raise ValueError("Enter finite numbers")
        result = operations[operation](a, b)
        if not isfinite(result):
            raise ValueError("Result outside the numeric range")
        return result
