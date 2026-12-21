# Employee Onboarding and Payroll Management System

## Project Overview

A Python-based backend application that manages employee
onboarding, employee records and payroll reporting using
REST APIs and a relational database.

## Technologies Used

- Python
- FastAPI
- SQLite
- SQL
- Pydantic
- Uvicorn
- Swagger UI
- Git

## Features

- Employee registration
- Employee record retrieval
- Employee information updates
- Employee deletion
- Duplicate employee validation
- Persistent database storage
- Department-wise payroll reporting
- CSV report generation

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Application health check |
| POST | /employees | Register employee |
| GET | /employees | Retrieve all employees |
| GET | /employees/{employee_id} | Retrieve employee by ID |
| PUT | /employees/{employee_id} | Update employee |
| DELETE | /employees/{employee_id} | Delete employee |
| GET | /reports/payroll | Generate payroll report |
| GET | /reports/payroll/download | Download CSV report |

## Installation

Create a virtual environment on Windows.

```powershell
python -m venv venv
```

Install dependencies.

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the application.

```powershell
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

## API Documentation

http://127.0.0.1:8000/docs

## Database

SQLite stores employee information locally.
The application creates the employee table on startup.

## Future Enhancements

- Oracle Cloud Infrastructure deployment
- Oracle Autonomous Database integration
- Oracle Integration Cloud workflows
- Authentication and authorization
- Docker containerization
- CI/CD pipeline implementation

## Project Status

Local development and learning project.
Use sample employee data only.