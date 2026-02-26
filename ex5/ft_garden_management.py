class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class PlantNameError(PlantError):
    pass


class PlantNameListError(PlantError):
    pass


class WaterError(GardenError):
    pass


class WaterLevelLow(WaterError):
    pass


class WaterLevelHigh(WaterError):
    pass


class SunlightError(GardenError):
    pass


class SunlightLow(SunlightError):
    pass


class SunlightHigh(SunlightError):
    pass


def check_plant_name(plant_name: str) -> None:
    plant_list_to_check = ["tomato", "lettuce", "rose"]
    if not plant_name:
        raise PlantNameError("Error adding plant: Plant name cannot be empty!")
    elif plant_name not in plant_list_to_check:
        raise PlantNameListError(f"Error adding plant: "
                                 f"Plant {plant_name} not in the list!")


def check_plant_water(water_level: int) -> None:
    if water_level < 1:
        raise WaterLevelLow(f"Water level {water_level} is too low (min 1)")
    elif water_level > 10:
        raise WaterLevelHigh(f"Water level {water_level} is too high (max 10)")


def check_plant_sun(sunlight_hours: int) -> None:
    if sunlight_hours < 2:
        raise SunlightLow(f"Sun level {sunlight_hours} is too low (min 2)")
    elif sunlight_hours > 12:
        raise SunlightHigh(f"Sun level {sunlight_hours} is too high (max 12)")


class GardenManager:

    def __init__(self, name: str) -> None:
        self.name = name
        self.plants = []

    class Plant:
        def __init__(self, name: str, water: int, sun: int) -> None:
            self.name = name
            self.water = water
            self.sun = sun

    def add_plant(self, plant) -> None:
        try:
            check_plant_name(plant.name)
            print(f"Added {plant.name} successfully")
            self.plants.append(plant)
        except PlantNameError as e:
            print(f"{e}")
        except PlantNameListError as e:
            print(f"{e}")

    def water_plants(self, water_added: int) -> None:
        print("Opening watering system")
        try:
            for plant in self.plants:
                plant.water += water_added
                print(f"Watering {plant.name} - success")
        except Exception:
            print("Error watering plant")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self) -> None:
        track_water_low = 0
        track_water_high = 0
        track_sun_low = 0
        track_sun_high = 0
        for plant in self.plants:
            try:
                check_plant_sun(plant.sun)
            except SunlightLow as e:
                print(f"Error checking {plant.name}: {e}")
                track_sun_low += 1
            except SunlightHigh as e:
                print(f"Error checking {plant.name}: {e}")
                track_sun_high += 1
            try:
                check_plant_water(plant.water)
            except WaterLevelLow as e:
                print(f"Error checking {plant.name}: {e}")
                track_water_low += 1
            except WaterLevelHigh as e:
                print(f"Error checking {plant.name}: {e}")
                track_water_high += 1
            else:
                print(f"{plant.name}: healthy "
                      f"(water: {plant.water}, sun: {plant.sun})")
        print("\nTesting error recovery...")
        if track_water_low > 0:
            print("Caught GardenError : Not enough water in tank")
        if track_water_high > 0:
            print("Caught GardenError : Too much water in tank")
        if track_sun_low > 0:
            print("Caught GardenError : Not enough sun in garden")
        if track_sun_high > 0:
            print("Caught GardenError : Too much sun in garden")
        print("System recovered and continuing...")
        print("All ressources cleaned up.")
        print("\nGarden management system test complete!")


def test_garden_management() -> None:

    garden1 = GardenManager("Garden")
    tomato = GardenManager.Plant("tomato", 5, 8)
    lettuce = GardenManager.Plant("lettuce", -15, -15)
    carrot = GardenManager.Plant("carrot", 0, 1)
    no_plant = GardenManager.Plant("", -2, -1)

    print("=== Garden Management System ===\n")

    print("Adding plants to garden...")
    garden1.add_plant(tomato)
    garden1.add_plant(lettuce)
    garden1.add_plant(carrot)
    garden1.add_plant(no_plant)

    print("\nWatering plants...")
    garden1.water_plants(2)

    print("\nChecking plant health...")
    garden1.check_plant_health()


def main() -> None:
    test_garden_management()


if __name__ == "__main__":
    main()
