# Python Payroll Engine

## Overview
A high-performance, type-safe Python payroll engine designed to calculate gross pay for hourly and salaried employees. 
The system efficiently indexes and manages employee profiles to process payroll with exact financial precision and 
zero external dependencies.

## Technical Highlights

* **$O(1)$ Hash Map Lookups:** Utilized `Dict[str, Employee]` indexed by unique employee IDs for instantaneous ($O(1)$) state access, eliminating linear $O(n)$ search bottlenecks.
* **Exact Financial Precision:** Built with Python's native `Decimal` module to prevent floating-point rounding errors inherent in standard binary floating-point calculations.
* **Zero-Dependency Unit Testing:** Designed with full test coverage using Python’s native `unittest` framework, ensuring strict code quality and edge-case validation without external package bloat.


## How to Run Tests
To clone the repository and execute the test suite locally, run the following command from the project root:

```bash
python3 -m unittest test_engine.py