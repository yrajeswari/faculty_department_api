from database.dbconnection import get_db_connection


# 1. Create Department
def create_department(department):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    INSERT INTO departments
    (department_name, department_code, description, status)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        department.department_name,
        department.department_code,
        department.description,
        department.status
    )

    cursor.execute(query, values)
    connection.commit()

    department_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return department_id


# 2. Get All Departments
def get_all_departments():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM departments")

    result = cursor.fetchall()

    cursor.close()
    connection.close()

    return result


# 3. Get Department By ID
def get_department_by_id(department_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM departments WHERE id = %s",
        (department_id,)
    )

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    return result


# 4. Update Department
def update_department(department_id, department):
    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
    UPDATE departments
    SET department_name=%s,
        department_code=%s,
        description=%s,
        status=%s
    WHERE id=%s
    """

    values = (
        department.department_name,
        department.department_code,
        department.description,
        department.status,
        department_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated = cursor.rowcount

    cursor.close()
    connection.close()

    return updated


# 5. Delete Department
def delete_department(department_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM departments WHERE id=%s",
        (department_id,)
    )

    connection.commit()

    deleted = cursor.rowcount

    cursor.close()
    connection.close()

    return deleted
