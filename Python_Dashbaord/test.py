
from database import create_connection

connection = create_connection()

if connection:
    try:
        cursor = connection.cursor()

        cursor.execute("SELECT DATABASE()")
        print("Connected database:", cursor.fetchone()[0])

        cursor.execute("SHOW TABLES")
        print("\nAvailable tables:")

        for table in cursor.fetchall():
            print(table[0])

        cursor.close()

    finally:
        connection.close()
