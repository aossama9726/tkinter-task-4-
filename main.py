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