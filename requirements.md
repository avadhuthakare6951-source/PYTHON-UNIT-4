# 2. Software Requirement Specification (SRS)

## 2.1 Functional Requirements
1. **Abstract Base Contract (Abstraction):** The system shall define an abstract class `Animal(ABC)` declaring abstract methods `make_sound()` and `eat()` so no incomplete species class can be instantiated.
2. **Species Subclassing (Inheritance):** The system shall derive `Lion` (with `mane_size`), `Elephant` (with `tusk_length`), and `Parrot` (with `wing_span`) from `Animal`, delegating common attributes (`name`, `age`, `health_level`) via `super().__init__()`.
3. **Private Health Encapsulation:** The system shall store health inside the private attribute `__health_level` and expose controlled read/write access through the `@property` decorator and `@health_level.setter`.
4. **Strict Range & Type Validation:** The health setter shall verify that incoming values are numeric (`int` or `float`, excluding `bool`) and within `0` to `100` inclusive; otherwise it shall raise a descriptive `ValueError`.
5. **Polymorphic Daily Routine Dispatch:** The system shall provide `daily_routine(animals_list)` that iterates over any list of `Animal` instances and invokes `__str__()`, `make_sound()`, and `eat()` dynamically without type-checking conditionals.
6. **Standardized Object Representation:** The base class shall implement `__str__()` to format each instance as `ClassName (Name: ..., Age: ..., Health: ...%)`.

## 2.2 Non-Functional Requirements
- **Data Integrity:** Name mangling prevents accidental external overwrites of `__health_level`, guaranteeing all updates pass through setter validation.
- **Extensibility:** Adding a new species (e.g., `Tiger` or `Giraffe`) requires only subclassing `Animal` and implementing `make_sound()` and `eat()`—zero changes to `daily_routine()`.
- **Reliability:** Invalid health assignments (e.g., `150` or `-10`) are rejected immediately without altering the animal's existing valid health state.
- **Modularity & Maintainability:** Core domain classes, routine orchestration, and test verification are cleanly structured alongside an independent Unit 4 OOP pillars demonstration script.
