from fastapi import APIRouter, HTTPException, status
from schemas.department import DepartmentCreate, DepartmentUpdate
from crud.department import (
    create_department,
    get_all_departments,
    get_department_by_id,
    update_department,
    delete_department
)

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


# 1. Create Department API
@router.post("/", status_code=status.HTTP_201_CREATED)
def add_department(department: DepartmentCreate):

    department_id = create_department(department)

    return {
        "message": "Department created successfully",
        "data": {
            "id": department_id,
            "department_name": department.department_name,
            "department_code": department.department_code,
            "status": department.status
        }
    }


# 2. Get All Departments API
@router.get("/")
def get_departments():

    departments = get_all_departments()

    return {
        "message": "Departments retrieved successfully",
        "data": departments
    }


# 3. Get Department By ID API
@router.get("/{department_id}")
def get_department(department_id: int):

    department = get_department_by_id(department_id)

    if not department:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    return {
        "message": "Department retrieved successfully",
        "data": department
    }


# 4. Update Department API
@router.put("/{department_id}")
def edit_department(
    department_id: int,
    department: DepartmentUpdate
):

    updated = update_department(department_id, department)

    if updated == 0 and get_department_by_id(department_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    return {
        "message": "Department updated successfully"
    }


# 5. Delete Department API
@router.delete("/{department_id}")
def remove_department(department_id: int):

    deleted = delete_department(department_id)

    if deleted == 0:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    return {
        "message": "Department deleted successfully"
    }
