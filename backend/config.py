import os
import pymysql


def get_db_connection():
    host = os.environ.get("MYSQLHOST", "localhost")
    port = int(os.environ.get("MYSQLPORT", 3306))
    user = os.environ.get("MYSQLUSER", "root")
    password = os.environ.get("MYSQLPASSWORD", "")
    database = os.environ.get("MYSQLDATABASE", "defaultdb")

    try:
        print(f"Connecting to database {database} at {host}:{port} as {user}")
        conn = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
            cursorclass=pymysql.cursors.DictCursor,
            charset="utf8mb4",
            autocommit=True,
            ssl={"ssl": {}},
        )
        return conn
    except Exception as e:
        print("Database connection error:", e)
        return None