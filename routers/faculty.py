from fastapi import APIRouter, HTTPException, Query, status

from schemas.faculty import FacultyCreate, FacultyUpdate

from crud.faculty import (
    create_faculty,
    get_faculty_by_id,
    list_faculty,
    update_faculty,
    delete_faculty
)

router = APIRouter(
    prefix="/faculty",
    tags=["Faculty"]
)


# 1. Create Faculty API
@router.post("/", status_code=status.HTTP_201_CREATED)
def add_faculty(faculty: FacultyCreate):

    faculty_id = create_faculty(faculty)

    return {
        "success": True,
        "message": "Faculty created successfully",
        "data": {
            "id": faculty_id
        }
    }


# 2. Get All Faculty API with Search, Filter, Pagination and Sorting
@router.get("/")
def read_faculty(
    faculty_name: str | None = None,
    department_id: int | None = Query(default=None, gt=0),
    designation: str | None = None,
    faculty_status: str | None = Query(default=None, alias="status"),
    search: str | None = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    sort_by: str = "id",
    sort_order: str = Query(default="asc", pattern="^(asc|desc)$")
):

    faculty, total = list_faculty(
        faculty_name=faculty_name,
        department_id=department_id,
        designation=designation,
        status=faculty_status,
        search=search,
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order
    )

    return {
        "success": True,
        "message": "Faculty retrieved successfully",
        "data": faculty,
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": (total + page_size - 1) // page_size
        }
    }


# 3. Get Faculty By ID API
@router.get("/{faculty_id}")
def read_faculty_by_id(faculty_id: int):

    faculty = get_faculty_by_id(faculty_id)

    if faculty is None:
        raise HTTPException(
            status_code=404,
            detail="Faculty not found"
        )

    return {
        "success": True,
        "message": "Faculty retrieved successfully",
        "data": faculty
    }


# 4. Update Faculty API
@router.put("/{faculty_id}")
def edit_faculty(
    faculty_id: int,
    faculty: FacultyUpdate
):

    updated = update_faculty(faculty_id, faculty)

    if updated == 0 and get_faculty_by_id(faculty_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Faculty not found"
        )

    return {
        "success": True,
        "message": (
            "Faculty updated successfully"
            if updated > 0
            else "No changes were required"
        ),
        "data": {
            "id": faculty_id
        }
    }


# 5. Delete Faculty API
@router.delete("/{faculty_id}")
def remove_faculty(faculty_id: int):

    deleted = delete_faculty(faculty_id)

    if deleted == 0:
        raise HTTPException(
            status_code=404,
            detail="Faculty not found"
        )

    return {
        "success": True,
        "message": "Faculty deleted successfully",
        "data": {
            "id": faculty_id
        }
    }
