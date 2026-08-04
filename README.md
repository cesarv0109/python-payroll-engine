# Python Payroll Engine

## Overview
A high-performance, type-safe Python payroll engine designed to calculate gross pay for hourly and salaried employees.
The system efficiently indexes employee profiles in memory while persisting relational data to a zero-config SQLite backend, processing payroll with exact financial precision.
## Technical Highlights

* **$O(1)$ Hash Map Lookups:** Utilized `Dict[str, Employee]` indexed by unique employee IDs for instantaneous ($O(1)$) state access, eliminating linear $O(n)$ search bottlenecks.
* **Relational SQLite Persistence:** Integrated a modular database manager (`db_manager.py`) using Python's standard `sqlite3` library to persist employee records without external server dependencies.
* **Modular Domain Architecture:** Decoupled data models (`models.py`), persistence (`db_manager.py`), and execution logic (`Engine.py`) to prevent dependency cycles and maintain type safety.
* **Exact Financial Precision:** Built with Python's native `Decimal` module across all wage calculations to prevent binary floating-point rounding errors.
* **Zero-Dependency Unit Testing:** Designed with full test coverage using Python’s native `unittest` framework, ensuring strict code quality and edge-case validation without external package bloat.

## Quick Start

```python
from datetime import date
from models import Employee
from Engine import PayrollEngine

# Initialize engine (automatically sets up SQLite database)
engine = PayrollEngine()

# Add an employee (saves to memory + SQLite database)
emp = Employee(
    id="EMP-101",
    first_name="Cesar",
    last_name="Valdez",
    ssn="XXX-XX-1234",
    hire_date=date(2026, 1, 15)
)
engine.add_employee(emp)

## How to Run Tests
To clone the repository and execute the test suite locally, run the following command from the project root:

```bash
python3 -m unittest test_engine.py