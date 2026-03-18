from database import get_connection

def name_check(e_name):
    if e_name.strip() == "":
        return False
    else:
        return True

def salary_check(salary):
    if salary < 0:
        return False
    else:
        return True