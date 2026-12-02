# 4. Flowchart Representation

Terminals use `[ START / END ]`, decision points use `< Decision? >`, and processing steps appear in plain text.

## 4.1 Encapsulated Health Level Validation (`health_level.setter`)

```text
[ START ]
    |
    v
Receive incoming health value
    |
    v
< isinstance(value, (int, float)) and not isinstance(value, bool) ? >
    |-- No  --> Raise ValueError("Health level must be a numeric value.") --> [ END ]
    |
    |-- Yes --> Proceed to range check
    v
< 0 <= value <= 100 ? >
    |-- No  --> Raise ValueError("Invalid health value...") --> [ END ]
    |
    |-- Yes --> Set self.__health_level = int(value)
    v
[ END ]
```

## 4.2 Polymorphic Daily Routine Dispatch (`daily_routine`)

```text
[ START ]
    |
    v
Print "STARTING WILDLIFE RESERVE DAILY ROUTINE"
    |
    v
< More animals remaining in animals_list ? >  <---------------------+
    |-- No  --> Print "DAILY ROUTINE COMPLETED" --> [ END ]         |
    |                                                               |
    |-- Yes --> Fetch next animal object                            |
    v                                                               |
Print animal summary via __str__()                                  |
    |                                                               |
    v                                                               |
Invoke animal.make_sound() [Polymorphic Override]                   |
    |                                                               |
    v                                                               |
Invoke animal.eat() [Polymorphic Override]                          |
    |                                                               |
    +---------------------------------------------------------------+
```
