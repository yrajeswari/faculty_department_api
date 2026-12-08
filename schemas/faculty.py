from pydantic import BaseModel, Field, EmailStr
from typing import Optional


class FacultyCreate(BaseModel):
    faculty_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    phone: Optional[str] = Field(default=None, max_length=15)
    designation: str
    department_id: int = Field(gt=0)
    status: str = "Active"


class FacultyUpdate(BaseModel):
    faculty_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    phone: Optional[str] = Field(default=None, max_length=15)
    designation: str
    department_id: int = Field(gt=0)
    status: str