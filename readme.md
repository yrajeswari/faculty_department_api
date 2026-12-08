# Faculty and Department Management API

## Project Description
A REST API project developed using Python FastAPI and MySQL.

This project manages faculty members and departments.

## Technologies Used
- Python
- FastAPI
- MySQL
- Pydantic
- Uvicorn
- Swagger UI
- Git and Github

## Project Modules

### 1. Department
- Create Department
- Get All Departments
- Get Department By ID
- Update Department
- Delete Department

### 2. Faculty
- Create Faculty
- Get All Faculty
- Get Faculty By ID
- Update Faculty
- Delete Faculty

## Additional Features
- Search Faculty
- Filter by Department
- Filter by Designation
- Filter by Status
- Pagination
- Sorting
- Input Validation
- Error Handling

## Run Project

Install dependencies and run [database/schema.sql](database/schema.sql) in MySQL Workbench to create the database and tables.

```powershell
py -m pip install -r requirements.txt
.\start-api.ps1
```

Enter the password for your MySQL Workbench connection when prompted. The launcher defaults to `localhost:3306` and database `faculty_db`. Use `-MySqlHost`, `-MySqlPort`, `-MySqlUser`, and `-MySqlDatabase` to match your Workbench connection.

If port 8000 is in use, run `.\start-api.ps1 -ApiPort 8001` and open [Swagger UI on port 8001](http://127.0.0.1:8001/docs).

## Test the API in Swagger UI

1. Open [Swagger UI](http://127.0.0.1:8000/docs) after starting the server.
2. Expand an operation under **Departments** or **Faculty** and click **Try it out**.
3. Fill in any required fields, then click **Execute** to see the status code and response body.

To test both flows, create a department first. Use the returned `data.id` as the `department_id` when creating a faculty record. Delete the faculty record before deleting its department.

## Database
Database Name: faculty_db

Tables:
- departments
- faculty

## Developer
Python FastAPI Project
