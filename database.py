import oracledb

def get_connection():
    return oracledb.connect(
        user="aysel",
        password="12345",
        dsn="localhost:1521/orcl"
    )