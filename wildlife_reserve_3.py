"""
PYTHON OOP MINI-PROJECT UNIT 4 DELIVERABLE
The "Wildlife Reserve" Simulation
Object-Oriented Backend System Implementation (wildlife_reserve_3.py)
"""

from abc import ABC, abstractmethod


class Animal(ABC):
    """Abstract base class representing a generic animal in the wildlife reserve."""

    def __init__(self, name: str, age: int, health_level: int = 100):
        self.name = name
        self.age = age
        self.__health_level = 100  # Private attribute using name mangling
        self.health_level = health_level  # Uses setter for initial validation

    @property
    def health_level(self) -> int:
        """Getter for the animal's private health level."""
        return self.__health_level

    @health_level.setter
    def health_level(self, value: int) -> None:
        """Setter for the animal's health level with strict validation (0-100)."""
        if not isinstance(value, (int, float)):
            raise ValueError("Health level must be a numeric value.")
        if value < 0 or value > 100:
            raise ValueError(
                f"Invalid health value ({value}): Health level must be between 0 and 100."
            )
        self.__health_level = int(value)

    @abstractmethod
    def make_sound(self) -> None:
        """Abstract method to output the animal's characteristic sound."""
        pass

    @abstractmethod
    def eat(self) -> None:
        """Abstract method to describe the animal's feeding behavior."""
        pass

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__} (Name: {self.name}, "
            f"Age: {self.age}, Health: {self.__health_level}%)"
        )


class Lion(Animal):
    """Derived class representing a Lion."""

    def __init__(self, name: str, age: int, mane_size: str, health_level: int = 100):
        super().__init__(name, age, health_level)
        self.mane_size = mane_size

    def make_sound(self) -> None:
        print(f"[Sound] {self.name} the Lion (Mane: {self.mane_size}) lets out a thunderous ROAR!")

    def eat(self) -> None:
        print(f"[Feeding] {self.name} the Lion is tearing into fresh meat.")


class Elephant(Animal):
    """Derived class representing an Elephant."""

    def __init__(self, name: str, age: int, tusk_length: float, health_level: int = 100):
        super().__init__(name, age, health_level)
        self.tusk_length = tusk_length

    def make_sound(self) -> None:
        print(f"[Sound] {self.name} the Elephant (Tusks: {self.tusk_length}m) raises its trunk and TRUMPETS loudly!")

    def eat(self) -> None:
        print(f"[Feeding] {self.name} the Elephant is munching on fresh leaves, fruits, and vegetation.")


class Parrot(Animal):
    """Derived class representing a Parrot."""

    def __init__(self, name: str, age: int, wing_span: float, health_level: int = 100):
        super().__init__(name, age, health_level)
        self.wing_span = wing_span

    def make_sound(self) -> None:
        print(f"[Sound] {self.name} the Parrot (Wingspan: {self.wing_span}m) SQUAWKS and mimics the reserve staff!")

    def eat(self) -> None:
        print(f"[Feeding] {self.name} the Parrot is cracking open seeds, nuts, and berries.")


def daily_routine(animals_list: list[Animal]) -> None:
    """Executes polymorphic daily sound and feeding routines for all animals."""
    print("============================================================")
    print("STARTING WILDLIFE RESERVE DAILY ROUTINE")
    print("============================================================")
    for animal in animals_list:
        print(f"Checking on: {animal}")
        animal.make_sound()
        animal.eat()
    print("============================================================")
    print("DAILY ROUTINE COMPLETED")
    print("============================================================")


if __name__ == "__main__":
    print("Global Wildlife Trust: Reserve Management System")
    print("Testing Encapsulation & Health Validation")

    simba = Lion("Simba", 5, "Large Golden", health_level=95)
    dumbo = Elephant("Dumbo", 12, 1.4, health_level=88)
    rio = Parrot("Rio", 3, 0.45, health_level=92)

    print(f"Initial Health of Simba: {simba.health_level}%")
    simba.health_level = 80
    print(f"Updated Health of Simba (after minor injury): {simba.health_level}%")

    try:
        print("Attempting to set Dumbo's health to 150...")
        dumbo.health_level = 150
    except ValueError as e:
        print(f"Validation Caught Error: {e}")

    try:
        print("Attempting to set Rio's health to -10...")
        rio.health_level = -10
    except ValueError as e:
        print(f"Validation Caught Error: {e}")

    print("Testing Private Attribute Protection")
    try:
        print(simba.__health_level)
    except AttributeError as e:
        print(f"Access Denied (AttributeError caught as expected): {e}")

    daily_routine([simba, dumbo, rio])
