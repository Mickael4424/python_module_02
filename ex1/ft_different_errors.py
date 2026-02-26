def test_error_types(error_type: int, test_value: int | str | dict) -> None:

    if error_type == 0:
        print("\nTesting ValueError...")
        try:
            int(test_value)
        except ValueError as e:
            print(f"Caught {type(e).__name__}: invalid literal for int()")

    elif error_type == 1:
        print("\nTesting ZeroDivisionError...")
        try:
            4 / int(test_value)
        except ZeroDivisionError as e:
            print(f"Caught {type(e).__name__}: division by zero")

    elif error_type == 2:
        print("\nTesting FileNotFoundError...")
        filename = test_value
        try:
            with open(filename, 'r'):
                pass
        except FileNotFoundError as e:
            print(f"Caught {type(e).__name__}: No such file '{filename}'")

    elif error_type == 3:
        print("\nTesting KeyError...")
        try:
            print(test_value['missing_plant'])
        except KeyError as e:
            print(f"Caught {type(e).__name__}: 'missing_plant'")

    elif error_type == 4:
        print("\nTesting multiple errors together...")
        try:
            if isinstance(test_value, str):
                int(test_value)
            elif isinstance(test_value, int) and test_value == 0:
                4 / test_value
            elif isinstance(test_value, dict):
                print(test_value['missing_plant'])
            else:
                open(test_value, 'r')
        except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
            print("Caught an error, but program continues!")


def garden_operations() -> None:

    print("=== Garden Error Types Demo ===")

    test_error_types(0, 'abc')

    test_error_types(1, 0)

    test_error_types(2, "missing.txt")

    plant_dict = {'flower': 5, 'lettuce': 4}
    test_error_types(3, plant_dict)

    test_error_types(4, 'abc')

    print("\nAll error types tested successfully!")


def main() -> None:
    garden_operations()


if __name__ == "__main__":
    main()
