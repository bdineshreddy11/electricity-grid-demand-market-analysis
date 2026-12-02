
import mysql.connector
from dotenv import load_dotenv
from pathlib import Path
import os

# Locate the existing project .env file
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = PROJECT_ROOT / ".env"

load_dotenv(ENV_PATH)

def create_connection():

    try:
        connection = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST"),
            port=int(os.getenv("MYSQL_PORT", 3306)),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE")
        )

        if connection.is_connected():
            print("MySQL connection successful!")

        return connection

    except mysql.connector.Error as error:
        print(f"MySQL connection failed: {error}")
        return None
