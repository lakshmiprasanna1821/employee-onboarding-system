import csv
import io
from fastapi.responses import StreamingResponse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from database import get_connection, create_table
from contextlib import closing

app = FastAPI(
    title="Employee Onboarding System",
    version="2.0"
)

create_table()


class Employee(BaseModel):
    employee_id: int = Field(gt=0)
    name: str = Field(min_length=1)
    department: str = Field(min_length=1)
    salary: float = Field(gt=0)
    status: str = "Active"


@app.get("/")
def home():
    return {"message": "Employee database API is running"}


# CREATE employee
@app.post("/employees", status_code=201)
def add_employee(employee: Employee):
    with closing(get_connection()) as conn:
        cursor = conn.execute("""
            INSERT INTO employees
            (employee_id, name, department, salary, status)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(employee_id) DO NOTHING
        """, (
            employee.employee_id,
            employee.name,
            employee.department,
            employee.salary,
            employee.status
        ))

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=409,
                detail="Employee ID already exists"
            )

        conn.commit()

    return {"message": "Employee registered successfully"}


# READ all employees
@app.get("/employees")
def get_employees():
    with closing(get_connection()) as conn:
        rows = conn.execute(
            "SELECT * FROM employees ORDER BY employee_id"
        ).fetchall()

        return [dict(row) for row in rows]


# READ employee by ID
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    with closing(get_connection()) as conn:
        row = conn.execute(
            "SELECT * FROM employees WHERE employee_id = ?",
            (employee_id,)
        ).fetchone()

        if row is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return dict(row)


# UPDATE employee
@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, employee: Employee):
    if employee_id != employee.employee_id:
        raise HTTPException(
            status_code=400,
            detail="Employee ID mismatch"
        )

    with closing(get_connection()) as conn:
        cursor = conn.execute("""
            UPDATE employees
            SET name=?, department=?, salary=?, status=?
            WHERE employee_id=?
        """, (
            employee.name,
            employee.department,
            employee.salary,
            employee.status,
            employee_id
        ))

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        conn.commit()

    return {"message": "Employee updated successfully"}


# DELETE employee
@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    with closing(get_connection()) as conn:
        cursor = conn.execute(
            "DELETE FROM employees WHERE employee_id=?",
            (employee_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        conn.commit()

    return {"message": "Employee deleted successfully"}
@app.get("/reports/payroll")
def payroll_report():
    with closing(get_connection()) as conn:

        cursor = conn.execute("""
            SELECT
                department,
                COUNT(*) AS active_employees,
                SUM(salary) AS total_payroll,
                AVG(salary) AS average_salary
            FROM employees
            WHERE status = 'Active'
            GROUP BY department
            ORDER BY total_payroll DESC
        """)

        return [dict(row) for row in cursor.fetchall()]

@app.get("/reports/payroll/download")
def download_payroll():

    records = payroll_report()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Department",
        "Active Employees",
        "Total Payroll",
        "Average Salary"
    ])

    for row in records:
        writer.writerow([
            row["department"],
            row["active_employees"],
            row["total_payroll"],
            row["average_salary"]
        ])

    output.seek(0)

    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=payroll_report.csv"
        }
    )