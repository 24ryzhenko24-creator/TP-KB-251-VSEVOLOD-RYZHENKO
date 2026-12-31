"""Тема 6. Завдання 1. Калькулятор із записом введення, дій і результатів."""

import logging
from pathlib import Path

if not __package__:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from topic06.task1 import operations


def main(log_path=None, input_fn=input, print_fn=print):
    if log_path is None:
        log_path = Path(__file__).with_name("calc.log")

    logger = logging.getLogger("rgr.topic06.calculator")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    try:
        handler = logging.FileHandler(log_path, encoding="utf-8")
    except OSError as error:
        print_fn("Cannot open log:", error)
        return
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)

    try:
        while True:
            operation = operations.read_operation(input_fn)
            logger.info("Operation entered: %s", operation)
            if operation == "X":
                logger.info("Program closed")
                print_fn("Calculator closed")
                return
            if operation not in operations.OPERATIONS:
                logger.warning("Unknown operation: %s", operation)
                print_fn("Unknown operation")
                continue

            raw_a, raw_b = operations.read_raw_numbers(input_fn)
            logger.info("Data entered: a=%s, b=%s", raw_a, raw_b)
            try:
                a = float(raw_a)
                b = float(raw_b)
                result = operations.calculate(a, b, operation)
            except ValueError as error:
                logger.warning("Operation %s failed: %s", operation, error)
                print_fn("Error:", error)
                continue
            logger.info("Result: %s %s %s = %s", a, operation, b, result)
            print_fn("Result:", result)
    finally:
        logger.removeHandler(handler)
        handler.close()


if __name__ == "__main__":
    main()
