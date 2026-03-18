from database import get_connection

def insert_employee(e_id, e_name, salary, d_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO emp VALUES (:1, :2, :3, :4)",
                   (e_id, e_name, salary, d_id))
    conn.commit()
    conn.close()

def select_employee():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM emp")
    rows = cursor.fetchall()
    conn.close()
    return rows

def salary_d():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM emp ORDER BY salary DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows