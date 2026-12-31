"""Тема 3. Завдання 3. Методи словників."""


def dict_methods_demo():
    """Return the state or result after each required dictionary action."""
    source = {"a": 1, "b": 2}
    examples = {}
    values = source.copy()
    values.update({"c": 3})
    examples["update"] = values
    values = source.copy()
    del values["b"]
    examples["del"] = values
    values = source.copy()
    values.clear()
    examples["clear"] = values
    examples["keys"] = list(source.keys())
    examples["values"] = list(source.values())
    examples["items"] = list(source.items())
    return examples


def main():
    for method, result in dict_methods_demo().items():
        print(f"{method}: {result}")


if __name__ == "__main__":
    main()
