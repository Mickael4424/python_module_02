def check_plant_health(plant_name: str, water_level: int,
                       sunlight_hours: int) -> str:
    plant_list_to_check = ["tomato", "lettuce", "rose"]
    if not plant_name:
        raise ValueError("Error: Plant name cannot be empty!")
    elif plant_name not in plant_list_to_check:
        raise ValueError(f"Error: Plant {plant_name} not in the list!")
    if water_level < 1:
        raise ValueError(f"Error: Water level "
                         f"{water_level} is too low (min 1)")
    elif water_level > 10:
        raise ValueError(f"Error: Water level "
                         f"{water_level} is too high (max 10)")
    if sunlight_hours < 2:
        raise ValueError(f"Error: Sunlight hours "
                         f"{sunlight_hours} is too low (min 2)")
    elif sunlight_hours > 12:
        raise ValueError(f"Error: Sunlight hours "
                         f"{sunlight_hours} is too high (max 12)")
    return f"Plant '{plant_name}' is healthy!"


def test_plant_check() -> None:
    print("=== Garden Plant Health Checker ===")

    print("\nTesting good values...")
    try:
        result = check_plant_health("tomato", 4, 5)
        print(result)
    except ValueError as e:
        print(f"{e}")

    print("\nTesting empty plant name...")
    try:
        check_plant_health("", 4, 5)
    except ValueError as e:
        print(f"{e}")

    print("\nTesting bad water level...")
    try:
        check_plant_health("tomato", 15, 10)
    except ValueError as e:
        print(f"{e}")

    print("\nTesting bad sunlight hours...")
    try:
        check_plant_health("tomato", 5, 0)
    except ValueError as e:
        print(f"{e}")

    print("\nAll error raising tests completed!")


def main() -> None:
    test_plant_check()


if __name__ == "__main__":
    main()
