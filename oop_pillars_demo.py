"""
Standalone Demonstration of Python's 4 Core OOP Pillars in a Reserve Context
Unit 4: Abstraction, Inheritance, Encapsulation, and Polymorphism
Student: Avadhut Shivaji Thakare | PRN: 2126umlm1174
Institution: Sanjivani University | Course: 26UAMES101
"""

from abc import ABC, abstractmethod


# 1. ABSTRACTION: Enforcing an abstract interface
class ReserveUnit(ABC):
    @abstractmethod
    def status_report(self) -> str:
        pass


# 2. ENCAPSULATION: Protecting private capacity with @property
class Enclosure(ReserveUnit):
    def __init__(self, zone_name: str, capacity: int):
        self.zone_name = zone_name
        self.__capacity = 1
        self.capacity = capacity

    @property
    def capacity(self) -> int:
        return self.__capacity

    @capacity.setter
    def capacity(self, new_cap: int) -> None:
        if isinstance(new_cap, bool) or not isinstance(new_cap, int) or new_cap <= 0:
            raise ValueError("Capacity must be greater than 0.")
        self.__capacity = new_cap

    def status_report(self) -> str:
        return f"Zone '{self.zone_name}' | Max Capacity: {self.__capacity}"


# 3. INHERITANCE: Extending Enclosure for specialized habitats
class AviaryEnclosure(Enclosure):
    def __init__(self, zone_name: str, capacity: int, dome_height_m: float):
        super().__init__(zone_name, capacity)
        self.dome_height_m = dome_height_m

    def status_report(self) -> str:
        return (
            f"Aviary '{self.zone_name}' | Capacity: {self.capacity} | "
            f"Dome: {self.dome_height_m}m"
        )


# 4. POLYMORPHISM: Uniform call across base and derived objects
if __name__ == "__main__":
    zones = [
        Enclosure("Savannah North", 12),
        AviaryEnclosure("Tropical Canopy", 30, 18.5),
    ]
    for z in zones:
        print("OOP Demo ->", z.status_report())
