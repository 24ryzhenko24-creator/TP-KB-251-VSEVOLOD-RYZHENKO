"""Тема 7. Завдання 3. Введення даних для об'єктного калькулятора."""


def run_calculator(calculator, input_fn=input, print_fn=print):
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
            print_fn("Result:", calculator.calculate(a, b, operation))
        except ValueError as error:
            print_fn("Error:", error)
