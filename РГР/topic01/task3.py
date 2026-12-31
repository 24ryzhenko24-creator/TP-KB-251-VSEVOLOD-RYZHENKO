"""Тема 1. Завдання 3. Дискримінант квадратного рівняння."""

from math import isfinite
from decimal import Decimal, localcontext


def discriminant(a, b, c):
    if a == 0:
        raise ValueError("a must be nonzero for a quadratic equation")
    if not all(isfinite(x) for x in (a, b, c)):
        raise ValueError("Enter finite coefficients")
    # Keep a repeated root intact for inputs like 1, 0.2, 0.01.
    with localcontext() as context:
        context.prec = 40
        a, b, c = Decimal(str(a)), Decimal(str(b)), Decimal(str(c))
        exact = b * b - 4 * a * c
        value = float(exact)
    if exact and value == 0:
        raise ValueError("Coefficients are too small")
    if not isfinite(value):
        raise ValueError("Use finite coefficients of smaller magnitude")
    return value


def main():
    print("For ax² + bx + c = 0, enter the coefficients:")
    try:
        a = float(input("a: "))
        b = float(input("b: "))
        c = float(input("c: "))
        print("Discriminant:", discriminant(a, b, c))
    except (ValueError, OverflowError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
