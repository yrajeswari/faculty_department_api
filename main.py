from fastapi import FastAPI
from database.dbconnection import get_db_connection
from routers import department,faculty

app = FastAPI(
     title="faculty and department management API",
     description="CRUD,search,filter,pagination and sorting APIs",
     version="1.0.0",
     docs_url="/docs",
     redoc_url="/redoc",)

app.include_router(department.router)
app.include_router(faculty.router)
@app.get("/")
def get_faculty():

    with get_db_connection() as connection, connection.cursor(dictionary=True) as cursor:
        cursor.execute("SELECT * FROM faculty")

        result = cursor.fetchall()

        return {
            "status": "success",
            "data": result
        }
