import sqlite3
from pathlib import Path

DATABASE = Path(__file__).with_name("employees.db")

def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                salary REAL NOT NULL CHECK (salary > 0),
                status TEXT NOT NULL DEFAULT 'Active'
            )
        """)

        connection.commit()
        print("Employee table created successfully")

    finally:
        connection.close()

if __name__ == "__main__":
    create_table()