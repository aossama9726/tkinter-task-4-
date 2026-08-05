# garage system task 4 
import json
import os
from tkinter import *
from abc import ABC, abstractmethod
import tkinter as tk
from tkinter import ttk, messagebox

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

class GarageGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Garage Management System")
        self.geometry("850x620")
        
        self.manager = GarageManager()
        
        self.container = ttk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.show_login_screen()

    def show_login_screen(self):
        self.clear_container()
        
        frame = ttk.Frame(self.container, padding=20)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(frame, text="Welcome ya ged3an", font=("Helvetica", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

        ttk.Label(frame, text="Username:").grid(row=1, column=0, sticky="e", pady=5)
        username_entry = ttk.Entry(frame)
        username_entry.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Password:").grid(row=2, column=0, sticky="e", pady=5)
        password_entry = ttk.Entry(frame, show="*")
        password_entry.grid(row=2, column=1, pady=5)

        def attempt_login():
            user = username_entry.get().strip()
            pwd = password_entry.get().strip()
            if user == "ahmed" and pwd == "123":
                self.show_main_dashboard()
            else:
                messagebox.showerror("Access Denied", "Invalid Credentials!")

        ttk.Button(frame, text="Login", command=attempt_login).grid(row=3, column=0, columnspan=2, pady=15)

    def show_main_dashboard(self):
        self.clear_container()

        header = ttk.Frame(self.container, padding=10)
        header.pack(fill="x")
        ttk.Label(header, text="Radiator Springs Garage Dashboard", font=("Helvetica", 14, "bold")).pack(side="left")
        ttk.Button(header, text="Logout", command=self.show_login_screen).pack(side="right")

        self.notebook = ttk.Notebook(self.container)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.create_checkin_tab()
        self.create_view_tab()
        self.create_tuneup_tab()
        self.create_retire_tab()

    def create_checkin_tab(self):
        tab = ttk.Frame(self.notebook, padding=15)
        self.notebook.add(tab, text="Check-In Vehicle")

        ttk.Label(tab, text="Vehicle Type:").grid(row=0, column=0, sticky="w", pady=5)
        type_var = tk.StringVar(value="Racer")
        type_combo = ttk.Combobox(tab, textvariable=type_var, values=["Racer", "SupportVehicle", "AmbulanceCar"], state="readonly")
        type_combo.grid(row=0, column=1, pady=5, sticky="w")

        labels = ["Car Number:", "Name:", "Age:", "Racing Team:", "Speed (km/h):", "Capacity (L):"]
        entries = {}
        
        for i, text in enumerate(labels, start=1):
            ttk.Label(tab, text=text).grid(row=i, column=0, sticky="w", pady=3)
            e = ttk.Entry(tab)
            e.grid(row=i, column=1, pady=3, sticky="we")
            entries[text] = e

        dynamic_frame = ttk.Frame(tab)
        dynamic_frame.grid(row=7, column=0, columnspan=2, pady=10, sticky="w")

        dyn_entries = {}

        def update_dynamic_fields(*args):
            for child in dynamic_frame.winfo_children():
                child.destroy()
            dyn_entries.clear()

            vtype = type_var.get()
            if vtype == "Racer":
                ttk.Label(dynamic_frame, text="Races Completed:").grid(row=0, column=0, sticky="w", pady=3)
                e1 = ttk.Entry(dynamic_frame)
                e1.grid(row=0, column=1, pady=3)
                dyn_entries["races"] = e1

                ttk.Label(dynamic_frame, text="Laps Completed:").grid(row=1, column=0, sticky="w", pady=3)
                e2 = ttk.Entry(dynamic_frame)
                e2.grid(row=1, column=1, pady=3)
                dyn_entries["laps"] = e2

            elif vtype == "SupportVehicle":
                ttk.Label(dynamic_frame, text="Crew Size:").grid(row=0, column=0, sticky="w", pady=3)
                e1 = ttk.Entry(dynamic_frame)
                e1.grid(row=0, column=1, pady=3)
                dyn_entries["crew"] = e1

                ttk.Label(dynamic_frame, text="Reliability Rating (%):").grid(row=1, column=0, sticky="w", pady=3)
                e2 = ttk.Entry(dynamic_frame)
                e2.grid(row=1, column=1, pady=3)
                dyn_entries["reliability"] = e2

            elif vtype == "AmbulanceCar":
                ttk.Label(dynamic_frame, text="Medical Equip Level (1-5):").grid(row=0, column=0, sticky="w", pady=3)
                e1 = ttk.Entry(dynamic_frame)
                e1.grid(row=0, column=1, pady=3)
                dyn_entries["equip"] = e1

                ttk.Label(dynamic_frame, text="Siren Loudness (dB):").grid(row=1, column=0, sticky="w", pady=3)
                e2 = ttk.Entry(dynamic_frame)
                e2.grid(row=1, column=1, pady=3)
                dyn_entries["siren"] = e2

        type_var.trace_add("write", update_dynamic_fields)
        update_dynamic_fields()

        def submit_checkin():
            try:
                num = entries["Car Number:"].get().strip()
                name = entries["Name:"].get().strip()
                age = entries["Age:"].get().strip()
                team = entries["Racing Team:"].get().strip()
                spd = entries["Speed (km/h):"].get().strip()
                cap = entries["Capacity (L):"].get().strip()

                if num in self.manager.cars:
                    raise ValidationError("Car Number already exists.")

                vtype = type_var.get()
                if vtype == "Racer":
                    races = dyn_entries["races"].get().strip() or 0
                    laps = dyn_entries["laps"].get().strip() or 0
                    car = Racer(num, name, age, team, spd, cap, races, laps)
                elif vtype == "SupportVehicle":
                    crew = dyn_entries["crew"].get().strip() or 1
                    rel = dyn_entries["reliability"].get().strip() or 100.0
                    car = SupportVehicle(num, name, age, team, spd, cap, crew, rel)
                elif vtype == "AmbulanceCar":
                    equip = dyn_entries["equip"].get().strip() or 1
                    siren = dyn_entries["siren"].get().strip() or 100.0
                    car = AmbulanceCar(num, name, age, team, spd, cap, equip, siren)

                self.manager.cars[num] = car
                self.manager.save_data()
                messagebox.showinfo("Success", f"Vehicle '{name}' checked in successfully!")
                self.refresh_view_table()
            except ValidationError as ve:
                messagebox.showerror("Validation Error", str(ve))
            except Exception as e:
                messagebox.showerror("Error", f"Invalid Input: {e}")

        ttk.Button(tab, text="Check-In Vehicle", command=submit_checkin).grid(row=8, column=0, columnspan=2, pady=10)

    def create_view_tab(self):
        tab = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab, text="View Garage")

        cols = ("Number", "Type", "Name", "Team", "Speed", "Capacity", "Score")
        self.tree = ttk.Treeview(tab, columns=cols, show="headings")
        
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=105, anchor="center")

        self.tree.pack(fill="both", expand=True)
        self.refresh_view_table()

    def refresh_view_table(self):
        if hasattr(self, 'tree'):
            for item in self.tree.get_children():
                self.tree.delete(item)
            for car in self.manager.cars.values():
                vtype = car.__class__.__name__
                score = car.calculate_performance_score()
                self.tree.insert("", "end", values=(car.car_number, vtype, car.name, car.racing_team, car.speed, car.capacity, score))

    def create_tuneup_tab(self):
        tab = ttk.Frame(self.notebook, padding=15)
        self.notebook.add(tab, text="Search & Tune-Up")

        search_frame = ttk.Frame(tab)
        search_frame.pack(fill="x", pady=5)

        ttk.Label(search_frame, text="Car Number:").pack(side="left", padx=5)
        search_entry = ttk.Entry(search_frame)
        search_entry.pack(side="left", padx=5)

        form_frame = ttk.Frame(tab, padding=10)
        form_frame.pack(fill="both", expand=True)

        entries = {}

        def fetch_car():
            cnum = search_entry.get().strip()
            car = self.manager.cars.get(cnum)
            for child in form_frame.winfo_children():
                child.destroy()
            entries.clear()

            if not car:
                messagebox.showerror("Not Found", "Car number not found!")
                return

            ttk.Label(form_frame, text=f"Editing Car: {car.name} ({car.__class__.__name__})", font=("Helvetica", 11, "bold")).grid(row=0, column=0, columnspan=2, pady=10)
            
            fields = [("Name", car.name), ("Speed", car.speed), ("Capacity", car.capacity)]
            for i, (label, val) in enumerate(fields, start=1):
                ttk.Label(form_frame, text=f"{label}:").grid(row=i, column=0, sticky="w", pady=3)
                e = ttk.Entry(form_frame)
                e.insert(0, str(val))
                e.grid(row=i, column=1, pady=3)
                entries[label] = e

            def apply_tuneup():
                try:
                    car.name = entries["Name"].get()
                    car.speed = float(entries["Speed"].get())
                    car.capacity = float(entries["Capacity"].get())
                    self.manager.save_data()
                    messagebox.showinfo("Updated", "Car specifications updated successfully!")
                    self.refresh_view_table()
                except Exception as ex:
                    messagebox.showerror("Error", str(ex))

            ttk.Button(form_frame, text="Save Updates", command=apply_tuneup).grid(row=4, column=0, columnspan=2, pady=15)

        ttk.Button(search_frame, text="Search", command=fetch_car).pack(side="left", padx=5)

    def create_retire_tab(self):
        tab = ttk.Frame(self.notebook, padding=15)
        self.notebook.add(tab, text="Retire Vehicle")

        ttk.Label(tab, text="Enter Car Number to Retire:").pack(anchor="w", pady=5)
        retire_entry = ttk.Entry(tab)
        retire_entry.pack(anchor="w", pady=5)

        def confirm_retire():
            cnum = retire_entry.get().strip()
            if cnum not in self.manager.cars:
                messagebox.showerror("Error", "Car Number not found.")
                return

            car = self.manager.cars[cnum]
            if messagebox.askyesno("Confirm Retirement", f"Are you sure you want to retire '{car.name}'?"):
                del self.manager.cars[cnum]
                self.manager.save_data()
                messagebox.showinfo("Success", f"Car #{cnum} has been retired.")
                self.refresh_view_table()

        ttk.Button(tab, text="Retire Car", command=confirm_retire).pack(anchor="w", pady=10)

    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    app = GarageGUI()
    app.mainloop()