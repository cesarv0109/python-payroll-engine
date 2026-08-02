from dataclasses import dataclass, field
from decimal import Decimal
from typing import Dict
from enum import Enum
from datetime import date
from typing import List, Optional

class PayType(Enum):
    HOURLY = "HOURLY"
    SALARIED = "SALARIED"

@dataclass
class PayProfile:
    pay_type: PayType
    pay_rate: Decimal
    effective_date: date

@dataclass
class Employee:
    id: str
    first_name: str
    last_name: str
    ssn: str
    hire_date : date
    is_active: bool = True
    pay_history: List[PayProfile] = field(default_factory=list)

    '''def __init__(self, id: str, first_name: str, last_name: str, ssn: str,
                 hire_date: date):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.ssn = ssn
        self.hire_date = hire_date '''

    @property
    def current_pay_profile(self) -> PayProfile:
        if not self.pay_history:
            raise ValueError(f"Employee {self.id} has no assigned pay rate history.")
        return self.pay_history[-1]

class PayrollEngine:

    def __init__(self):
        self.employees: Dict[str, Employee] = {}

    def add_employee(self, employee: Employee):
        self.employees[employee.id] = employee

    def validate_hours(self, hours):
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






