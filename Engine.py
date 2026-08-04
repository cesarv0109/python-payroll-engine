from decimal import Decimal
from typing import Dict
from models import Employee, PayType, PayProfile
from db_manager import init_db, get_all_employees, save_employee

class PayrollEngine:

    def __init__(self):
        init_db() #Ensures database & table exist.
        self.employees: Dict[str, Employee] = {}
        self.load_from_db() #Loads existing data on startup.

    def load_from_db(self):
        """Populates in-memory dictionary from SQLite."""
        saved_employees = get_all_employees()
        for emp in saved_employees:
            self.employees[emp.id] = emp

    def add_employee(self, employee: Employee):
        #Update in memory O(1) ash map
        self.employees[employee.id] = employee
        #Persist new additions to SQLite database
        save_employee(employee)

    def validate_hours(self, hours: Decimal):
        return Decimal("0") <= hours <= Decimal("100")

    def calculate_gross_pay(self, employee_id: str, hours_worked: Decimal) -> Decimal:
        if employee_id not in self.employees:
            raise KeyError(f"Employee ID {employee_id} not found.")

        employee = self.employees[employee_id]

        if not employee.is_active:
            raise ValueError(f"Employee {employee_id} is inactive.")

        profile = employee.current_pay_profile

        #validate hours
        if not self.validate_hours(hours_worked):
            raise ValueError(f"Hours worked must be between 0 and 100.")


        if profile.pay_type == PayType.HOURLY:
            regular_hours = min(hours_worked, Decimal("40.0"))
            overtime_hours = max(Decimal("0"), hours_worked - Decimal("40.0"))
            overtime_rate = profile.pay_rate * Decimal("1.5")

            return (overtime_rate * overtime_hours) + (regular_hours * profile.pay_rate)

        #Logic for SALARIED employees - base weekly rate
        return profile.pay_rate

    def calculate_period_gross(self, employee_id: str, week1_hours: Decimal, week2_hours: Decimal) -> Decimal:
        week1_pay = self.calculate_gross_pay(employee_id, week1_hours)
        week2_pay = self.calculate_gross_pay(employee_id, week2_hours)
        return week1_pay + week2_pay






