# 3. Algorithm Design

## 3.1 Animal Initialization & Health Validation (`Animal.__init__` & `health_level.setter`)
1. Start.
2. Accept parameters `name`, `age`, and optional `health_level` (default `100`).
3. Assign `self.name = name`, `self.age = age`, and initialize private `self.__health_level = 100`.
4. Invoke the property setter via `self.health_level = health_level`.
5. Inside `health_level.setter`: check that `value` is numeric (`int` or `float` and not `bool`); if `False`, raise `ValueError`.
6. Check if `value < 0` or `value > 100`; if `True`, raise `ValueError` with the invalid value.
7. Assign `self.__health_level = int(value)`.
8. Stop.

## 3.2 Derived Species Instantiation (`Lion`, `Elephant`, `Parrot`)
1. Start.
2. Accept base parameters (`name`, `age`, `health_level`) plus species-specific attribute (`mane_size`, `tusk_length`, or `wing_span`).
3. Call `super().__init__(name, age, health_level)` to initialize and validate base fields.
4. Store the species-specific attribute on `self`.
5. Provide concrete overrides for `make_sound()` and `eat()`.
6. Stop.

## 3.3 Polymorphic Daily Routine (`daily_routine`)
1. Start.
2. Accept list parameter `animals_list` containing `Animal` subclass objects.
3. Print routine start banner.
4. For each `animal` in `animals_list`:
   - Print `f"Checking on: {animal}"` (invokes `__str__`).
   - Call `animal.make_sound()` (dynamic polymorphic dispatch).
   - Call `animal.eat()` (dynamic polymorphic dispatch).
5. Print routine completion banner.
6. Stop.
