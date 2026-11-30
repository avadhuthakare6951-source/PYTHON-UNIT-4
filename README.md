# PYTHON-UNIT-4
The Wildlife Reserve Simulation is a Python OOP project that models a wildlife management system using abstraction, inheritance, encapsulation, and polymorphism. It manages animals like lions, elephants, and parrots, validates health levels, protects private attributes, and demonstrates species-specific sounds, feeding behaviors, and daily routines
PROJECT TITLE: The "Wildlife Reserve" Simulation (Python OOP Mini-Project) ORGANIZATION: Global Wildlife Trust FILE REFERENCE: wildlife_reserve.py

OVERVIEW The "Wildlife Reserve" Simulation is an object-oriented backend management system developed in Python. Designed for the Global Wildlife Trust, the system models a diverse wildlife reserve by enforcing strict data integrity, clean behavioral separation, and modular extensibility. It serves as a practical implementation of the four core pillars of Object-Oriented Programming (OOP): Abstraction, Inheritance, Encapsulation, and Polymorphism.

CORE ARCHITECTURE & OOP PILLARS

Abstraction (ABC & @abstractmethod): The system defines an abstract base class named Animal. This blueprint prevents direct instantiation of generic animals and enforces a strict contract requiring all derived species to implement make_sound() and eat() methods.
Inheritance (Subclassing & super()): Three concrete species subclasses—Lion, Elephant, and Parrot—inherit common attributes (name, age, health_level) from Animal while introducing specialized characteristics (mane_size, tusk_length, and wing_span, respectively).
Encapsulation (Name Mangling & @property): Sensitive internal state data, specifically __health_level, is protected from unauthorized external modification via Python name mangling. Access and updates are strictly controlled through @property getters and setters, which validate that health values remain numeric and strictly within the 0 to 100 range.
Polymorphism (Method Overriding): The reserve's daily_routine() function iterates through a unified collection of heterogeneous animal objects, dynamically invoking each species' overridden make_sound() and eat() behaviors without needing to check specific object types.
SYSTEM VERIFICATION & OUTPUT Console execution confirms that the system reliably catches out-of-bounds health assignments (such as values below 0 or above 100) by raising ValueError exceptions, blocks direct access to private attributes with AttributeError protection, and smoothly executes polymorphic daily routines across all resident species
