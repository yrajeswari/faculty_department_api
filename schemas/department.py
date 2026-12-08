from pydantic import BaseModel, Field
from typing import Optional


class DepartmentCreate(BaseModel):
    department_name: str = Field(min_length=2, max_length=100)
    department_code: str = Field(min_length=2, max_length=20)
    description: Optional[str] = None
    status: str = "Active"


class DepartmentUpdate(BaseModel):
    department_name: str = Field(min_length=2, max_length=100)
    department_code: str = Field(min_length=2, max_length=20)
    description: Optional[str] = None
    status: str