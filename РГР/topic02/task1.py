"""Тема 2. Завдання 1. Корені квадратного рівняння."""

from math import sqrt, copysign, isfinite

if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from topic01.task3 import discriminant


def quadratic_roots(a, b, c):
    value = discriminant(a, b, c)
    if value < 0:
        return ()
    if value == 0:
        root = (-0.5 * b) / a
        if not isfinite(root):
            raise ValueError("Root outside the numeric range")
        return (root,)

    # Avoid subtracting nearly equal numbers. The product of roots is c/a.
    q = -0.5 * (b + copysign(sqrt(value), b))
    first, second = q / a, c / q
    if not isfinite(first) or not isfinite(second):
        raise ValueError("Root outside the numeric range")
    return tuple(sorted((first, second)))


def main():
    try:
        a = float(input("a: "))
        b = float(input("b: "))
        c = float(input("c: "))
        roots = quadratic_roots(a, b, c)
        print("Real roots:", roots if roots else "none")
    except (ValueError, ArithmeticError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
