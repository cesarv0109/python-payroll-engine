import unittest
from decimal import Decimal
from datetime import date
from Engine import PayType, PayProfile, Employee, PayrollEngine


class TestPayrollEngine(unittest.TestCase):
    engine: PayrollEngine

    def setUp(self):
        """Runs before every test to set up fresh objects."""
        self.engine = PayrollEngine()

        #Hourly employee ($20,00/hr)
        hourly_emp = Employee(
            id="EMP001",
            first_name="Jane",
            last_name="Smith",
            ssn="123-45-6789",
            hire_date=date(2012,1,23)
        )
        hourly_emp.pay_history.append(PayProfile(pay_type=PayType.HOURLY,pay_rate=Decimal("20.00"),effective_date=date(2012,1,23))
        )

        #Salaried employee ($2,000/wk)
        salaried_emp = Employee(
            id="EMP002",
            first_name="Rachel",
            last_name="Berry",
            ssn="123-45-6780",
            hire_date=date(2020,5,26)
        )
        salaried_emp.pay_history.append(PayProfile(pay_type=PayType.SALARIED, pay_rate=Decimal("2000.00"),effective_date=date(2020,5,26))
        )

        #Inactive employee
        inactive_emp = Employee(
            id="EMP003",
            first_name="John",
            last_name="Doe",
            ssn="555-82-4321",
            hire_date=date(2016,4,20),
            is_active=False
        )
        inactive_emp.pay_history.append(PayProfile(pay_type=PayType.HOURLY, pay_rate=Decimal("25.00"),effective_date=date(2022,3,4))
        )

        self.engine.add_employee(hourly_emp)
        self.engine.add_employee(salaried_emp)
        self.engine.add_employee(inactive_emp)

    # ~~ TESTS ~~
    def test_regular_hourly_pay(self):
        """Test standard 40-hour work week at $20.00/hr = $800.00/wk."""
        gross = self.engine.calculate_gross_pay("EMP001",Decimal("40.00"))
        self.assertEqual(gross, Decimal("800.00"), f"Incorrect pay calculated for employee {"EMP001"} with {40.00} hours.")

    def test_overtime_hourly_pay(self):
        """Test 44hr overtime calculation: 40hr @ $20 + 4hr @ $30 (1.5x) = $920.00."""
        gross = self.engine.calculate_gross_pay("EMP001", Decimal("44.00"))
        self.assertEqual(gross, Decimal("920.00"),f"Incorrect pay calculated for employee {"EMP001"} with overtime of {4.0} hours.")

    def test_salary_pay(self):
        """Salaried employees should be paid base rate regardless of hours entered. """
        gross = self.engine.calculate_gross_pay("EMP002", Decimal("80.00"))
        self.assertEqual(gross, Decimal("2000.00"), f"Incorrect pay calculated for salaried employee {"EMP002"} with {80.00} hours.")

    def test_calculate_period_gross(self):
        """Test bi-weekly calculation (40hrs week 1, 50hrs week2)."""
        period_gross = self.engine.calculate_period_gross(
            "EMP001", Decimal("40.00"),Decimal("50.00"))
        self.assertEqual(period_gross, Decimal("1900.00"), f"Incorrect pay calculated for bi-weekly payroll period for employee {"EMP001"}.")

    def test_invalid_hours_raises_error(self):
        """Hours over 100 or under 0 raises a ValueError."""
        with self.assertRaises(ValueError):
            self.engine.calculate_gross_pay("EMP001", Decimal("125.00"))

        with self.assertRaises(ValueError):
            self.engine.calculate_gross_pay("EMP001", Decimal("-7.50"))

        """A ValueError is also raised if employee is salaried."""
        with self.assertRaises(ValueError):
            self.engine.calculate_gross_pay("EMP002", Decimal("105.00"))

        with self.assertRaises(ValueError):
            self.engine.calculate_gross_pay("EMP002", Decimal("-5.0"))

    def test_inactive_employee_raises_error(self):
        """Calculating pay for an inactive employee should raise a ValueError."""
        with self.assertRaises(ValueError):
            self.engine.calculate_gross_pay("EMP003", Decimal("40.00"))

    def test_missing_employee_raises_error(self):
        """Searching for a non-existent employee should raise a KeyError."""
        with self.assertRaises(KeyError):
            self.engine.calculate_gross_pay("EMP999", Decimal("40.0"))


if __name__ == '__main__':
    unittest.main()
