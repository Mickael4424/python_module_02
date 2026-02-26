class PlantError(Exception):
    pass


def check_plant(plant: str) -> None:
    plant_list_to_check = ["tomato", "lettuce", "rose"]
    if plant is None:
        raise PlantError("Error: Cannot water None - invalid plant!")
    if plant not in plant_list_to_check:
        raise PlantError(f"Error: Cannot water {plant} - invalid plant!")


def water_plants(plant_list: list) -> None:
    print("\nTesting normal watering...")
    print("Opening watering system")
    try:
        for plant in plant_list:
            print(f"Watering {plant}")
    except PlantError as e:
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")
    print("Watering completed successfully!")


def test_watering_system(plant_list: list) -> None:
    print("\nTesting with error...")
    print("Opening watering system")
    try:
        for plant in plant_list:
            try:
                if plant == "None":
                    check_plant(None)
                else:
                    check_plant(plant)
                print(f"Watering {plant}")
            except PlantError as e:
                print(f"{e}")
                continue
    finally:
        print("Closing watering system (cleanup)")


def main() -> None:
    print("=== Garden Watering System ===")

    plants = ["tomato", "lettuce", "carrots"]
    water_plants(plants)

    plants = ["tomato", "lettuce", "carrots", "None"]
    test_watering_system(plants)

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
