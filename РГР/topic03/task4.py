"""Тема 3. Завдання 4. Позиція для вставки у відсортований список."""


def find_insert_position(sorted_values, new_value):
    for index, value in enumerate(sorted_values):
        if new_value <= value:
            return index
    return len(sorted_values)


def main():
    values = ["aa", "ee", "zz"]
    print("List:", values)
    new_value = input("New value: ")
    position = find_insert_position(values, new_value)
    values.insert(position, new_value)
    print("Position:", position)
    print("Result:", values)


if __name__ == "__main__":
    main()
