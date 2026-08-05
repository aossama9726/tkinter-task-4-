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

    @property
    def car_number(self):
        return self._car_number

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValidationError("Name must be a non-empty string.")
        self._name = value.strip()

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        try:
            value = int(value)
        except (ValueError, TypeError):
            raise ValidationError("Age must be a whole number.")
        if value < 0:
            raise ValidationError("Age cannot be negative.")
        self._age = value

