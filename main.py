# garage system task 4 
import json
import os
from tkinter import *
from abc import ABC, abstractmethod

DATA_FILE = "garage_data.json"

class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


class Car(ABC):
    def __init__(self, car_number, name, age, racing_team, speed, capacity):
        self._car_number = str(car_number)
        self.name = name
        self.age = age
        self.racing_team = racing_team
        self.speed = speed
        self.capacity = capacity

# add 001_01

    @property
    def car_number(self):
        return self._car_number

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValidationError("Name must be a string.")
        self._name = value.strip()

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        try:
            value = int(value)
        except (ValueError, TypeError):
            raise ValidationError("Age must be a Whole NO.")
        if value < 0:
            raise ValidationError("Age must be postive.")
        self._age = value

# add 001_02

    @property
    def racing_team(self):
        return self._racing_team

    @racing_team.setter
    def racing_team(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValidationError("Racing team must be a non-empty string.")
        self._racing_team = value.strip()

    @property
    def speed(self):
        return self._speed

    @speed.setter
    def speed(self, value):
        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValidationError("Speed must be a number.")
        if value <= 0:
            raise ValidationError("Speed must be a positive number.")
        self._speed = value

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValidationError("Capacity must be a number.")
        if value <= 0:
            raise ValidationError("Capacity must be a positive number.")
        self._capacity = value

    @abstractmethod
    def calculate_performance_score(self):
        pass

    @abstractmethod
    def display_info(self):
        pass

    def _base_to_dict(self):
        return {
            "car_number": self.car_number,
            "name": self.name,
            "age": self.age,
            "racing_team": self.racing_team,
            "speed": self.speed,
            "capacity": self.capacity,
        }

    @abstractmethod
    def to_dict(self):
        pass


    # types of cars 
class Racer(Car):
    def __init__(self, car_number, name, age, racing_team, speed, capacity,
                 races_completed=0, laps_completed=0):
        super().__init__(car_number, name, age, racing_team, speed, capacity)
        self.races_completed = races_completed
        self.laps_completed = laps_completed

    @property
    def races_completed(self):
        return self._races_completed

    @races_completed.setter
    def races_completed(self, value):
        try:
            value = int(value)
        except (ValueError, TypeError):
            raise ValidationError("Races completed must be a whole number.")
        if value < 0:
            raise ValidationError("Races completed cannot be negative.")
        self._races_completed = value

    @property
    def laps_completed(self):
        return self._laps_completed

    @laps_completed.setter
    def laps_completed(self, value):
        try:
            value = int(value)
        except (ValueError, TypeError):
            raise ValidationError("Laps completed must be a whole number.")
        if value < 0:
            raise ValidationError("Laps completed cannot be negative.")
        self._laps_completed = value

    def calculate_performance_score(self):
        score = (self.speed * 10) + (self.capacity * 1)
        return round(score, 2)

    def display_info(self):
        return (
            f"Type: Racer | Number: {self.car_number} | Name: {self.name} | "
            f"Team: {self.racing_team} | Score: {self.calculate_performance_score()}"
        )

    def to_dict(self):
        data = self._base_to_dict()
        data["type"] = "Racer"
        data["races_completed"] = self.races_completed
        data["laps_completed"] = self.laps_completed
        return data


class SupportVehicle(Car):
    def __init__(self, car_number, name, age, racing_team, speed, capacity,
                 crew_size=1, reliability_rating=100.0):
        super().__init__(car_number, name, age, racing_team, speed, capacity)
        self.crew_size = crew_size
        self.reliability_rating = reliability_rating

    @property
    def crew_size(self):
        return self._crew_size

    @crew_size.setter
    def crew_size(self, value):
        try:
            value = int(value)
        except (ValueError, TypeError):
            raise ValidationError("Crew size must be whole number.")
        if value <= 0:
            raise ValidationError("Crew size must be greater than zero.")
        self._crew_size = value

    @property
    def reliability_rating(self):
        return self._reliability_rating

    @reliability_rating.setter
    def reliability_rating(self, value):
        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValidationError("Reliability rating must be a number.")
        if not (0 <= value <= 100):
            raise ValidationError("Reliability rating must be between 0 and 100.")
        self._reliability_rating = value

    def calculate_performance_score(self):
        score = (self.speed * 5) + (self.capacity * 5)
        return round(score, 2)

    def display_info(self):
        return (
            f"Type: Support | Number: {self.car_number} | Name: {self.name} | "
            f"Team: {self.racing_team} | Score: {self.calculate_performance_score()}"
        )

    def to_dict(self):
        data = self._base_to_dict()
        data["type"] = "SupportVehicle"
        data["crew_size"] = self.crew_size
        data["reliability_rating"] = self.reliability_rating
        return data

# bonus ------------------------------------------------------------------------------------
class AmbulanceCar(Car):
    def __init__(self, car_number, name, age, racing_team, speed, capacity,
                 medical_equipment_level=1, siren_loudness=100.0):
        super().__init__(car_number, name, age, racing_team, speed, capacity)
        self.medical_equipment_level = medical_equipment_level
        self.siren_loudness = siren_loudness

    @property
    def medical_equipment_level(self):
        return self._medical_equipment_level

    @medical_equipment_level.setter
    def medical_equipment_level(self, value):
        try:
            value = int(value)
        except (ValueError, TypeError):
            raise ValidationError("Medical equipment level must be a whole number.")
        if not (1 <= value <= 5):
            raise ValidationError("Medical equipment level must be between 1 and 5.")
        self._medical_equipment_level = value

    @property
    def siren_loudness(self):
        return self._siren_loudness

    @siren_loudness.setter
    def siren_loudness(self, value):
        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValidationError("Siren loudness must be a number.")
        if value <= 0:
            raise ValidationError("Siren loudness must be positive.")
        self._siren_loudness = value

    def calculate_performance_score(self):
        score = (self.speed * 10) + (self.capacity * 10)
        return round(score, 2)

    def display_info(self):
        return (
            f"Type: Ambulance | Number: {self.car_number} | Name: {self.name} | "
            f"Team: {self.racing_team} | Score: {self.calculate_performance_score()}"
        )

    def to_dict(self):
        data = self._base_to_dict()
        data["type"] = "AmbulanceCar"
        data["medical_equipment_level"] = self.medical_equipment_level
        data["siren_loudness"] = self.siren_loudness
        return data    



# garage manger codes ============================================

class GarageManager:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.cars = {}
        self.load_data()

    def load_data(self):
        if not os.path.exists(self.data_file):
            return

        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                raw_data = json.load(f)
        except (json.JSONDecodeError, OSError) as e:
            print(f"[Warning] Could not read '{self.data_file}': {e}")
            return

        for record in raw_data:
            try:
                car = self._car_from_dict(record)
                self.cars[car.car_number] = car
            except (ValidationError, KeyError) as e:
                print(f"[Warning] Skipped record: {e}")

    def save_data(self):
        try:
            serializable = [car.to_dict() for car in self.cars.values()]
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump(serializable, f, indent=4)
        except OSError as e:
            print(f"[Error] Could not save data: {e}")

    @staticmethod
    def _car_from_dict(record):
        car_type = record["type"]
        if car_type == "Racer":
            return Racer(
                car_number=record["car_number"],
                name=record["name"],
                age=record["age"],
                racing_team=record["racing_team"],
                speed=record["speed"],
                capacity=record["capacity"],
                races_completed=record.get("races_completed", 0),
                laps_completed=record.get("laps_completed", 0),
            )
        elif car_type == "SupportVehicle":
            return SupportVehicle(
                car_number=record["car_number"],
                name=record["name"],
                age=record["age"],
                racing_team=record["racing_team"],
                speed=record["speed"],
                capacity=record["capacity"],
                crew_size=record.get("crew_size", 1),
                reliability_rating=record.get("reliability_rating", 100.0),
            )
        elif car_type == "AmbulanceCar":
            return AmbulanceCar(
                car_number=record["car_number"],
                name=record["name"],
                age=record["age"],
                racing_team=record["racing_team"],
                speed=record["speed"],
                capacity=record["capacity"],
                medical_equipment_level=record.get("medical_equipment_level", 1),
                siren_loudness=record.get("siren_loudness", 100.0),
            )
        else:
            raise ValidationError(f"Unknown car type: {car_type}")