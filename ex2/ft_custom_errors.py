class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def check_plant(name: str, sun: int, water: int) -> str:
    if sun < 2:
        raise PlantError(f"The {name} plant needs more sun!")
    elif sun > 12:
        raise PlantError(f"The {name} plant is wilting!")
    if water < 1:
        raise WaterError("Not enough water in the tank!")
    elif water > 10:
        raise WaterError("Too much water in the tank!")
    return f"{name} is healthy!"


def check_plant_error() -> None:
    print("\nTesting PlantError...")
    test_cases = [
        ("tomato", 1, 5),
        ("lettuce", 15, 5),
        ("mint", 8, 8),
    ]
    for name, sun, water in test_cases:
        try:
            result = check_plant(name, sun, water)
            print(f"Success: {result}")
        except PlantError as e:
            print(f"Caught {type(e).__name__}: {e}")


def check_water_error() -> None:
    print("\nTesting WaterError...")
    test_cases = [
        ("tomato", 5, 0),
        ("lettuce", 5, 15),
        ("mint", 8, 8)
    ]
    for name, sun, water in test_cases:
        try:
            result = check_plant(name, sun, water)
            print(f"Success: {result}")
        except WaterError as e:
            print(f"Caught {type(e).__name__}: {e}")


def check_all_garden_errors() -> None:
    print("\nTesting catching all garden errors...")
    test_cases = [
        ("tomato", 1, 5),
        ("lettuce", 5, 0),
        ("mint", 8, 8)
    ]
    for name, sun, water in test_cases:
        try:
            result = check_plant(name, sun, water)
            print(f"Success: {result}")
        except GardenError as e:
            print(f"Caught a garden error: {e}")


def check_valid_plants() -> None:
    print("\nTesting garden errors...")
    plants = [
        ("tomato", 8, 5),
        ("lettuce", 6, 7),
        ("mint", 5, 5)
    ]

    for name, sun, water in plants:
        try:
            result = check_plant(name, sun, water)
            print(f"Success: {result}")
        except GardenError as e:
            print(f"Unexpected error for valid plant: {e}")


def main() -> None:
    print("=== Custom Garden Errors Demo ===")
    check_plant_error()
    check_water_error()
    check_valid_plants()
    check_all_garden_errors()
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
