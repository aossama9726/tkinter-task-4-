# garage system task 4 
import json
import os
from tkinter import *
from abc import ABC, abstractmethod

DATA_FILE = "garage_data.json"

class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass