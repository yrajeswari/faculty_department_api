from fastapi import FastAPI
from database.dbconnection import get_db_connection
from routers import department, faculty
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(
    title="Faculty and Department Management API",
    description="CRUD, search, filter, pagination and sorting APIs",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.include_router(department.router)
app.include_router(faculty.router)

BASE_DIR = Path(__file__).resolve().parent /"frontend"

# Homepage
@app.get("/")
def home():
    return FileResponse(BASE_DIR / "index.html")


# CSS file
@app.get("/style.css")
def css():
    return FileResponse(
        BASE_DIR / "style.css",
        media_type="text/css"
    )


# Get all faculty records
@app.get("/faculty-data")
def get_faculty():

    with get_db_connection() as connection, connection.cursor(dictionary=True) as cursor:
        cursor.execute("SELECT * FROM faculty")
        result = cursor.fetchall()

        return {
            "status": "success",
            "data": result
        }
