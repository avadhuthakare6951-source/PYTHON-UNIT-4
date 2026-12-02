"""
Wildlife Reserve Simulation System
Unit 4: Object-Oriented Programming (Abstraction, Inheritance, Encapsulation, Polymorphism)
Student: Avadhut Shivaji Thakare | PRN: 2126umlm1174
Institution: Sanjivani University | Course: 26UAMES101
"""

from abc import ABC, abstractmethod


# ==============================================================================
# SECTION 1: ABSTRACT BASE CLASS (Abstraction & Encapsulation)
# ==============================================================================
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
        if isinstance(value, bool) or not isinstance(value, (int, float)):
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
            f"{self.__class__.__name__} "
            f"(Name: {self.name}, Age: {self.age}, Health: {self.health_level}%)"
        )


# ==============================================================================
# SECTION 2: DERIVED SPECIES CLASSES (Inheritance)
# ==============================================================================
class Lion(Animal):
    """Derived class representing a Lion in the reserve."""

    def __init__(self, name: str, age: int, mane_size: str, health_level: int = 100):
        super().__init__(name, age, health_level)
        self.mane_size = mane_size

    def make_sound(self) -> None:
        print(
            f"[Sound] {self.name} the Lion (Mane: {self.mane_size}) "
            f"lets out a thunderous ROAR!"
        )

    def eat(self) -> None:
        print(f"[Feeding] {self.name} the Lion is tearing into fresh meat.")


class Elephant(Animal):
    """Derived class representing an Elephant in the reserve."""

    def __init__(self, name: str, age: int, tusk_length: float, health_level: int = 100):
        super().__init__(name, age, health_level)
        self.tusk_length = tusk_length

    def make_sound(self) -> None:
        print(
            f"[Sound] {self.name} the Elephant (Tusks: {self.tusk_length}m) "
            f"raises its trunk and TRUMPETS loudly!"
        )

    def eat(self) -> None:
        print(
            f"[Feeding] {self.name} the Elephant is munching on "
            f"fresh leaves, fruits, and vegetation."
        )


class Parrot(Animal):
    """Derived class representing a Parrot in the reserve."""

    def __init__(self, name: str, age: int, wing_span: float, health_level: int = 100):
        super().__init__(name, age, health_level)
        self.wing_span = wing_span

    def make_sound(self) -> None:
        print(
            f"[Sound] {self.name} the Parrot (Wingspan: {self.wing_span}m) "
            f"SQUAWKS and mimics the reserve staff!"
        )

    def eat(self) -> None:
        print(
            f"[Feeding] {self.name} the Parrot is cracking open "
            f"seeds, nuts, and berries."
        )


# ==============================================================================
# SECTION 3: POLYMORPHIC DAILY ROUTINE DISPATCH
# ==============================================================================
def daily_routine(animals_list: list) -> None:
    """Executes uniform daily care across any collection of Animal subclasses."""
    print("\n" + "=" * 60)
    print("STARTING WILDLIFE RESERVE DAILY ROUTINE")
    print("=" * 60)

    for animal in animals_list:
        print(f"\nChecking on: {animal}")
        animal.make_sound()
        animal.eat()

    print("\n" + "=" * 60)
    print("DAILY ROUTINE COMPLETED")
    print("=" * 60)


# ==============================================================================
# SECTION 4: EXECUTION & VERIFICATION DRIVER
# ==============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Global Wildlife Trust: Reserve Management System")
    print("=" * 60)

    simba = Lion("Simba", 5, "Large Golden", 95)
    dumbo = Elephant("Dumbo", 12, 1.4, 88)
    rio = Parrot("Rio", 3, 0.45, 92)

    print("\n--- Testing Encapsulation & Health Validation ---")
    print(f"Initial Health of Simba: {simba.health_level}%")
    simba.health_level = 80
    print(f"Updated Health of Simba (after minor injury): {simba.health_level}%")

    print("Attempting to set Dumbo's health to 150...")
    try:
        dumbo.health_level = 150
    except ValueError as err:
        print(f"Validation Caught Error: {err}")

    print("Attempting to set Rio's health to -10...")
    try:
        rio.health_level = -10
    except ValueError as err:
        print(f"Validation Caught Error: {err}")

    print("\n--- Testing Private Attribute Protection ---")
    try:
        _ = simba.__health_level
    except AttributeError as err:
        print(f"Access Denied (AttributeError caught as expected): {err}")

    reserve_animals = [simba, dumbo, rio]
    daily_routine(reserve_animals)
