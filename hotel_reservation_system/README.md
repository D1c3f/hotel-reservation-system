# Hotel Reservation System

## 1. Introduction

### What is the application?
This application is a console-based Hotel Reservation System written in Python. It allows hotel staff to manage rooms, guests, and reservations.

### How to run the program?
```bash
python main.py
```

### How to use the program?
The program demonstrates the following actions:
- creating rooms and guests,
- making a reservation,
- calculating the bill,
- saving hotel data to a JSON file,
- loading saved data back into the system.

## 2. Body / Analysis

### Functional requirements implementation
The system includes these main entities:
- `Room` - abstract base class for rooms,
- `SingleRoom`, `DoubleRoom`, `SuiteRoom` - room subclasses,
- `Guest` - stores guest information,
- `Reservation` - stores reservation details,
- `Hotel` - central class that manages rooms, guests, and reservations.

### 4 OOP pillars
**Abstraction**
- `Room` is an abstract class that defines common room behavior.

**Encapsulation**
- Data fields are protected with underscore-prefixed attributes and accessed through methods/properties.

**Inheritance**
- `SingleRoom`, `DoubleRoom`, and `SuiteRoom` inherit from `Room`.

**Polymorphism**
- Different room types override `calculate_total_price()`.

### Design pattern
The project uses the **Factory Method** pattern through `RoomFactory`. It centralizes room object creation and makes the program easier to extend.

### Composition / Aggregation
The `Hotel` class aggregates rooms, guests, and reservations. The reservation object connects a guest with a room for a period of time.

### Reading from file and writing to file
The `JsonStorage` class saves and loads data in JSON format.

### Testing
Core functionality is covered using Python's `unittest` framework.

## 3. Results
- The system successfully creates and manages hotel rooms, guests, and reservations.
- Different room types apply different pricing rules.
- Reservation data can be saved to and loaded from a JSON file.
- Unit tests verify the core business logic.
- The project demonstrates practical OOP usage in Python.

## 4. Conclusions
This coursework achieved the goal of creating a Python-based Hotel Reservation System using object-oriented programming. The application demonstrates all four OOP pillars, file handling, unit testing, and a design pattern. In the future, the system could be extended with a graphical interface, date availability checks, and payment integration.
