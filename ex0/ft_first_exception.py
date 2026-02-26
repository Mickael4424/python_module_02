def check_temperature(temp_str: str) -> int | None:

    print(f"\nTesting temperature: {temp_str}")

    try:
        temperature = int(temp_str)
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
        return None

    if temperature < 0:
        print(f"Error: {temperature}°C is too cold for plants (min 0°C)")
        return None
    elif temperature > 40:
        print(f"Error: {temperature}°C is too hot for plants (max 40°C)")
        return None

    print(f"Temperature {temperature}°C is perfect for plants!")
    return temperature


def test_temperature_input() -> None:

    print("=== Garden Temperature Checker ===")

    check_temperature('25')
    check_temperature('abc')
    check_temperature('100')
    check_temperature('-50')

    print("\nAll tests completed - program didn't crash!")


def main() -> None:
    test_temperature_input()


if __name__ == "__main__":
    main()
