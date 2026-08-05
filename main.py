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