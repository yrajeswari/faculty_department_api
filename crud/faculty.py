from database.dbconnection import get_db_connection


FACULTY_SORT_COLUMNS = {
    "id": "f.id",
    "faculty_name": "f.faculty_name",
    "email": "f.email",
    "phone": "f.phone",
    "designation": "f.designation",
    "department_id": "f.department_id",
    "department_name": "d.department_name",
    "status": "f.status",
}


# 1. Create Faculty
def create_faculty(faculty):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    INSERT INTO faculty
    (faculty_name, email, phone, designation, department_id, status)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        faculty.faculty_name,
        faculty.email,
        faculty.phone,
        faculty.designation,
        faculty.department_id,
        faculty.status
    )

    cursor.execute(query, values)
    connection.commit()

    faculty_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return faculty_id


# 2. Get All Faculty
def get_all_faculty():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT f.*, d.department_name
        FROM faculty f
        JOIN departments d
        ON f.department_id = d.id
    """)

    result = cursor.fetchall()

    cursor.close()
    connection.close()

    return result


def list_faculty(
    *, faculty_name, department_id, designation, status, search,
    page, page_size, sort_by, sort_order
):
    source = "FROM faculty f JOIN departments d ON f.department_id = d.id"
    conditions = []
    values = []

    if faculty_name is not None:
        conditions.append("f.faculty_name LIKE %s")
        values.append(f"%{faculty_name}%")
    for column, value in (
        ("f.department_id", department_id),
        ("f.designation", designation),
        ("f.status", status),
    ):
        if value is not None:
            conditions.append(f"{column} = %s")
            values.append(value)
    if search:
        conditions.append("(f.faculty_name LIKE %s OR f.email LIKE %s OR f.designation LIKE %s)")
        values.extend([f"%{search}%"] * 3)
    if conditions:
        source += " WHERE " + " AND ".join(conditions)

    sort_column = FACULTY_SORT_COLUMNS.get(sort_by, "f.id")
    direction = "DESC" if sort_order == "desc" else "ASC"
    order_by = f"{sort_column} {direction}"
    if sort_column != "f.id":
        order_by += ", f.id ASC"
    offset = (page - 1) * page_size

    with get_db_connection() as connection, connection.cursor(dictionary=True) as cursor:
        cursor.execute(f"SELECT COUNT(*) AS total {source}", tuple(values))
        total = cursor.fetchone()["total"]
        cursor.execute(
            f"SELECT f.*, d.department_name {source} ORDER BY {order_by} LIMIT %s OFFSET %s",
            (*values, page_size, offset),
        )
        return cursor.fetchall(), total


# 3. Get Faculty By ID
def get_faculty_by_id(faculty_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT f.*, d.department_name
        FROM faculty f
        JOIN departments d
        ON f.department_id = d.id
        WHERE f.id = %s
    """, (faculty_id,))

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    return result


# 4. Update Faculty
def update_faculty(faculty_id, faculty):
    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
    UPDATE faculty
    SET faculty_name=%s,
        email=%s,
        phone=%s,
        designation=%s,
        department_id=%s,
        status=%s
    WHERE id=%s
    """

    values = (
        faculty.faculty_name,
        faculty.email,
        faculty.phone,
        faculty.designation,
        faculty.department_id,
        faculty.status,
        faculty_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated = cursor.rowcount

    cursor.close()
    connection.close()

    return updated


# 5. Delete Faculty
def delete_faculty(faculty_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM faculty WHERE id=%s",
        (faculty_id,)
    )

    connection.commit()

    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    return deleted
