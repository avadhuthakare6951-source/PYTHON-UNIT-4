# 7. Testing & Debugging Report

## Test Matrix (12 Cases)

| # | Test Case Action | Test Input | Expected Result | Actual Result |
|---|---|---|---|---|
| 1 | Abstract Class Instantiation Guard | `Animal("Test", 4)` | Raises `TypeError` preventing direct instantiation | Pass - abstract contract enforced |
| 2 | Valid Lion Subclass Creation | `Lion("Simba", 5, "Large Golden", 95)` | Initializes base + `mane_size`; `health = 95` | Pass - attributes initialized cleanly |
| 3 | Valid Health Update via Setter | `simba.health_level = 80` | Updates private health to `80%` | Pass - getter returns `80` |
| 4 | Reject Health Above 100 | `dumbo.health_level = 150` | Raises `ValueError`; Dumbo remains at `88%` | Pass - upper bound enforced |
| 5 | Reject Negative Health Value | `rio.health_level = -10` | Raises `ValueError`; Rio remains at `92%` | Pass - lower bound enforced |
| 6 | Reject Non-Numeric Health | `simba.health_level = "high"` | Raises `ValueError("Health level must be a numeric value.")` | Pass - type guard triggered |
| 7 | Boundary Values (0 & 100) | `rio.health_level = 0` then `100` | Both boundary values accepted without error | Pass - inclusive range verified |
| 8 | Private Attribute Protection | Access `simba.__health_level` externally | Raises `AttributeError` due to name mangling | Pass - direct access blocked |
| 9 | String Formatting (`__str__`) | `str(dumbo)` | `Elephant (Name: Dumbo, Age: 12, Health: 88%)` | Pass - exact format returned |
| 10 | Polymorphic `daily_routine()` | `daily_routine([simba, dumbo, rio])` | Calls species-specific `make_sound()` & `eat()` for all 3 | Pass - dynamic dispatch worked |
| 11 | Float Health Truncation | `simba.health_level = 84.7` | Converts and stores as integer `84` | Pass - stored cleanly as `int` |
| 12 | OOP Pillars Demo Script | Run `python oop_pillars_demo.py` | Executes all 4 OOP pillar demonstrations cleanly | Pass - zero runtime errors |

## Sample Console Verification Output

```text
============================================================
Global Wildlife Trust: Reserve Management System
============================================================

--- Testing Encapsulation & Health Validation ---
Initial Health of Simba: 95%
Updated Health of Simba (after minor injury): 80%
Attempting to set Dumbo's health to 150...
Validation Caught Error: Invalid health value (150): Health level must be between 0 and 100.
Attempting to set Rio's health to -10...
Validation Caught Error: Invalid health value (-10): Health level must be between 0 and 100.

--- Testing Private Attribute Protection ---
Access Denied (AttributeError caught as expected): 'Lion' object has no attribute '__health_level'

============================================================
STARTING WILDLIFE RESERVE DAILY ROUTINE
============================================================

Checking on: Lion (Name: Simba, Age: 5, Health: 80%)
[Sound] Simba the Lion (Mane: Large Golden) lets out a thunderous ROAR!
[Feeding] Simba the Lion is tearing into fresh meat.

Checking on: Elephant (Name: Dumbo, Age: 12, Health: 88%)
[Sound] Dumbo the Elephant (Tusks: 1.4m) raises its trunk and TRUMPETS loudly!
[Feeding] Dumbo the Elephant is munching on fresh leaves, fruits, and vegetation.

Checking on: Parrot (Name: Rio, Age: 3, Health: 92%)
[Sound] Rio the Parrot (Wingspan: 0.45m) SQUAWKS and mimics the reserve staff!
[Feeding] Rio the Parrot is cracking open seeds, nuts, and berries.

============================================================
DAILY ROUTINE COMPLETED
============================================================
```

## Errors Identified & Resolved During Development
1. **Bypassing Setter During Initialization:** Assigning `self.__health_level = health_level` directly inside `__init__` allowed invalid initial values (like `-5`) to slip past validation. Fixed by routing initial assignment through `self.health_level = health_level` so the setter runs at construction time.
2. **Missing Abstract Method Implementation:** Leaving `eat()` unimplemented in a prototype subclass raised `TypeError: Can't instantiate abstract class` at runtime. Resolved by implementing both `make_sound()` and `eat()` across `Lion`, `Elephant`, and `Parrot`.
3. **Boolean Passing `isinstance(value, int)` Check:** In Python, `bool` is a subclass of `int`. Added an explicit `isinstance(value, bool)` guard alongside numeric bounds validation and clean integer casting to ensure only valid numeric percentages are stored.
