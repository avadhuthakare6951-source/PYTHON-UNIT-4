# Analysis of the Four Core OOP Pillars: The "Wildlife Reserve" Simulation

## 1. Abstraction
* **Python Mechanism:** `abc.ABC` (Abstract Base Class) and the `@abstractmethod` decorator.
* **Implementation in Project:** The `Animal` class inherits from `ABC` and declares `make_sound()` and `eat()` as abstract methods without concrete bodies.
* **Architectural Impact:**
  * Prevents direct instantiation of a generic `Animal` object (`TypeError` is raised if attempted), ensuring only concrete species exist in the reserve.
  * Establishes a strict interface contract: every derived species class (`Lion`, `Elephant`, `Parrot`) is forced to implement both `make_sound()` and `eat()` before it can be instantiated.

## 2. Inheritance
* **Python Mechanism:** Class subclassing (`class Subclass(Animal):`) and constructor chaining via `super().__init__()`.
* **Implementation in Project:** Three concrete species classes—`Lion`, `Elephant`, and `Parrot`—inherit common state (`name`, `age`, `health_level`) and utility methods (`__str__()`, property getters/setters) from `Animal`, while extending them with species-specific attributes:
  * `Lion` adds `mane_size` (e.g., `"Large Golden"`).
  * `Elephant` adds `tusk_length` (e.g., `1.4m`).
  * `Parrot` adds `wing_span` (e.g., `0.45m`).
* **Architectural Impact:**
  * Eliminates code duplication by centralizing health validation and string formatting inside the base class.
  * Enables straightforward horizontal scaling—adding a new species (e.g., `Tiger` or `Zebra`) requires minimal boilerplate.

## 3. Encapsulation
* **Python Mechanism:** Private attribute name mangling (`self.__health_level`) paired with `@property` getter and `@health_level.setter` methods.
* **Implementation in Project:** The internal health metric is stored in `self.__health_level` (mangled internally by Python to `_Animal__health_level`). Both initialization (`__init__`) and external updates route through the `health_level` setter, which enforces type checking (`int`/`float`) and boundary constraints (`0 <= value <= 100`).
* **Architectural Impact:**
  * Protects object integrity against invalid states—attempting to assign `150` to Dumbo or `-10` to Rio triggers a `ValueError` rather than corrupting reserve records.
  * Blocks accidental or unauthorized external mutation—attempting to read or modify `simba.__health_level` directly raises an `AttributeError`.

## 4. Polymorphism
* **Python Mechanism:** Method overriding and dynamic dispatch across heterogeneous object collections.
* **Implementation in Project:** Each subclass overrides `make_sound()` and `eat()` with species-specific console behaviors. The `daily_routine(animals_list)` function iterates over a mixed list `[simba, dumbo, rio]` and invokes `animal.make_sound()` and `animal.eat()` uniformly without type-checking (`isinstance`).
* **Architectural Impact:**
  * Decouples the routine controller (`daily_routine`) from concrete species implementations.
  * Allows the system to execute distinct, species-appropriate behaviors dynamically at runtime through a single unified interface.
