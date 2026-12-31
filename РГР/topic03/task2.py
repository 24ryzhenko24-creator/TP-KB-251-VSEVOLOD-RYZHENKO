"""Тема 3. Завдання 2. Методи списків."""


def list_methods_demo():
    """Return the state after each required list method."""
    source = [3, 1, 2]
    examples = {}

    values = source.copy()
    values.extend([4, 5])
    examples["extend"] = values
    values = source.copy()
    values.append(4)
    examples["append"] = values
    values = source.copy()
    values.insert(1, 9)
    examples["insert"] = values
    values = source.copy()
    values.remove(1)
    examples["remove"] = values
    values = source.copy()
    values.clear()
    examples["clear"] = values
    values = source.copy()
    values.sort()
    examples["sort"] = values
    values = source.copy()
    values.reverse()
    examples["reverse"] = values
    values = source.copy()
    examples["copy"] = values
    return examples


def main():
    for method, result in list_methods_demo().items():
        print(f"{method}(): {result}")


if __name__ == "__main__":
    main()
