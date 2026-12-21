from database import get_connection

conn = get_connection()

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

for row in cursor.fetchall():
    print(dict(row))

conn.close()