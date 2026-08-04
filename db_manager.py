import sqlite3
from datetime import date
from decimal import Decimal
from Engine import PayProfile, PayType
from models import Employee

def init_db(db_name="payroll.db"):
    """Creates the SQLite database and the employees table if it does not exist."""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    #Create a table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees(
        id TEXT PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        SSN TEXT NOT NULL,
        hire_date TEXT NOT NULL,
        is_active INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def save_employee(employee: Employee, db_name="payroll.db"):
    """Persists a complete Employee object into SQLite."""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO employees (id, first_name, last_name, ssn, hire_date, is_active)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        employee.id,
        employee.first_name,
        employee.last_name,
        employee.ssn,
        employee.hire_date.isoformat(),
        1 if employee.is_active else 0
    ))

    conn.commit()
    conn.close()

def get_all_employees(db_name="payroll.db"):
    """Fetches all employee records from SQLite and converts them into Employee objects."""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("SELECT id, first_name, last_name, ssn, hire_date, is_active FROM employees")
    rows = cursor.fetchall()
    conn.close()

    employees = []
    for row in rows:
        emp_id, first_name, last_name, ssn, hire_str, is_active_int = row

        emp = Employee(
            id=emp_id,
            first_name=first_name,
            last_name=last_name,
            ssn=ssn,
            hire_date=date.fromisoformat(hire_str),
            is_active=bool(is_active_int)
        )
        employees.append(emp)

    return employees

#Local test runner
if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")