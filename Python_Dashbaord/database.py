
import mysql.connector
from dotenv import load_dotenv
from pathlib import Path
import os
import streamlit as st

# Load local .env file
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = PROJECT_ROOT / ".env"
load_dotenv(ENV_PATH)

def get_db_config():
    try:
        # Streamlit Cloud credentials
        if hasattr(st, "secrets") and "MYSQL_HOST" in st.secrets:
            return {
                "host": st.secrets["MYSQL_HOST"],
                "port": int(st.secrets.get("MYSQL_PORT", 3306)),
                "user": st.secrets["MYSQL_USER"],
                "password": st.secrets["MYSQL_PASSWORD"],
                "database": st.secrets["MYSQL_DATABASE"]
            }

        # Local .env credentials
        return {
            "host": os.getenv("MYSQL_HOST"),
            "port": int(os.getenv("MYSQL_PORT", 3306)),
            "user": os.getenv("MYSQL_USER"),
            "password": os.getenv("MYSQL_PASSWORD"),
            "database": os.getenv("MYSQL_DATABASE")
        }

    except Exception as error:
        st.error(f"Database configuration error: {error}")
        return None

def create_connection():
    try:
        config = get_db_config()

        if not config or not all([
            config["host"],
            config["user"],
            config["password"],
            config["database"]
        ]):
            st.error("MySQL credentials are missing.")
            return None

        connection = mysql.connector.connect(
            **config,
            connection_timeout=15
        )

        if connection.is_connected():
            return connection

    except mysql.connector.Error as error:
        st.error(f"MySQL connection failed: {error}")

    return None