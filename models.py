from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum
from datetime import date
from typing import List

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