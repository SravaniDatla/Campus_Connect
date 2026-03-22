import os
import pymysql

def get_db_connection():
    host = os.getenv('MYSQLHOST', os.getenv('MYSQL_HOST', 'localhost'))
    user = os.getenv('MYSQLUSER', os.getenv('MYSQL_USER', 'root'))
    password = os.getenv('MYSQLPASSWORD', os.getenv('MYSQL_PASSWORD', 'Root@123'))
    database = os.getenv('MYSQL_DATABASE', os.getenv('MYSQL_DB', 'campusconnect'))
    port = int(os.getenv('MYSQLPORT', os.getenv('MYSQL_PORT', 3306)))

    try:
        print(f"Connecting to database {database} at {host}:{port} as {user}")
        conn = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
            cursorclass=pymysql.cursors.DictCursor,
            charset='utf8mb4',
            autocommit=True,
        )
        return conn
    except Exception as e:
        print("Database connection error:", e)
        return None