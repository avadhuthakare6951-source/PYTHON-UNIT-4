# 1. Business Problem Statement

**Project:** Wildlife Reserve Simulation System (Unit 4: Object-Oriented Programming)  
**Student:** Avadhut Shivaji Thakare | **PRN:** 2126umlm1174  
**Institution:** Sanjivani University | **Course:** 26UAMES101

## Problem Context
The Global Wildlife Trust manages diverse animal species across large conservation reserves. Without a structured Object-Oriented backend, reserve management software suffers from:
- Scattered procedural logic across different animal types.
- Inconsistent species-specific behaviors (such as feeding and vocalization tracking).
- Accidental corruption of sensitive animal health metrics (e.g., negative percentages or values exceeding 100%).
- High maintenance overhead whenever a new species is introduced.

## Core Objectives
The reserve administration requires a clean, extensible Python Object-Oriented system that can:
1. **Enforce a strict behavioral contract** across all species using an Abstract Base Class (`Animal`) with `ABC` and `@abstractmethod`.
2. **Model species-specific traits cleanly** through Inheritance (`Lion`, `Elephant`, and `Parrot`), reusing shared base initialization via `super()`.
3. **Protect sensitive health data** (`__health_level`) from direct external tampering using name mangling and enforce a strict `0-100` range via `@property` getters and setters.
4. **Execute unified care routines** across mixed species collections dynamically using Polymorphism (`daily_routine(animals_list)`).
5. **Provide clear string representations** (`__str__`) and raise descriptive `ValueError` / `AttributeError` diagnostics on invalid operations.
