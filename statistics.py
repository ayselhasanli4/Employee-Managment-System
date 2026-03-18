from database import get_connection

def min_salary():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT MIN(salary) FROM emp")
    row = cursor.fetchone()
    conn.close()
    return row[0]

def max_salary():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT MAX(salary) FROM emp")
    row = cursor.fetchone()
    conn.close()
    return row[0]