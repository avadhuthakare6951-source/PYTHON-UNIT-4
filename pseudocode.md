# 5. Pseudocode

```text
BEGIN WildlifeReserveSimulation

    ABSTRACT CLASS Animal
        PRIVATE __health_level

        CONSTRUCTOR(name, age, health_level = 100)
            self.name <- name
            self.age <- age
            self.__health_level <- 100
            SET_HEALTH(health_level)
        END CONSTRUCTOR

        PROPERTY GET health_level()
            RETURN self.__health_level
        END PROPERTY

        PROPERTY SET health_level(value)
            IF NOT IS_NUMERIC(value) OR IS_BOOLEAN(value) THEN
                RAISE ValueError("Health level must be a numeric value.")
            END IF
            IF value < 0 OR value > 100 THEN
                RAISE ValueError("Invalid health value: must be between 0 and 100.")
            END IF
            self.__health_level <- INTEGER(value)
        END PROPERTY

        ABSTRACT METHOD make_sound()
        ABSTRACT METHOD eat()

        METHOD to_string()
            RETURN CLASS_NAME + " (Name: " + name + ", Age: " + age + ", Health: " + health_level + "%)"
        END METHOD
    END CLASS

    CLASS Lion EXTENDS Animal
        CONSTRUCTOR(name, age, mane_size, health_level = 100)
            CALL SUPER(name, age, health_level)
            self.mane_size <- mane_size
        END CONSTRUCTOR

        METHOD make_sound() -> DISPLAY "[Sound] " + name + " the Lion (Mane: " + mane_size + ") lets out a thunderous ROAR!"
        METHOD eat()        -> DISPLAY "[Feeding] " + name + " the Lion is tearing into fresh meat."
    END CLASS

    CLASS Elephant EXTENDS Animal
        CONSTRUCTOR(name, age, tusk_length, health_level = 100)
            CALL SUPER(name, age, health_level)
            self.tusk_length <- tusk_length
        END CONSTRUCTOR

        METHOD make_sound() -> DISPLAY "[Sound] " + name + " the Elephant (Tusks: " + tusk_length + "m) raises its trunk and TRUMPETS loudly!"
        METHOD eat()        -> DISPLAY "[Feeding] " + name + " the Elephant is munching on fresh leaves, fruits, and vegetation."
    END CLASS

    CLASS Parrot EXTENDS Animal
        CONSTRUCTOR(name, age, wing_span, health_level = 100)
            CALL SUPER(name, age, health_level)
            self.wing_span <- wing_span
        END CONSTRUCTOR

        METHOD make_sound() -> DISPLAY "[Sound] " + name + " the Parrot (Wingspan: " + wing_span + "m) SQUAWKS and mimics the reserve staff!"
        METHOD eat()        -> DISPLAY "[Feeding] " + name + " the Parrot is cracking open seeds, nuts, and berries."
    END CLASS

    FUNCTION daily_routine(animals_list)
        DISPLAY "STARTING WILDLIFE RESERVE DAILY ROUTINE"
        FOR EACH animal IN animals_list
            DISPLAY "Checking on: " + animal.to_string()
            CALL animal.make_sound()
            CALL animal.eat()
        END FOR
        DISPLAY "DAILY ROUTINE COMPLETED"
    END FUNCTION

END WildlifeReserveSimulation
```
