"""Database connection configuration loaded from environment variables."""

import os
from dotenv import load_dotenv
import pymysql

load_dotenv()

HOST = os.getenv("DB_HOST", "localhost")
PORT = int(os.getenv("DB_PORT", "3306"))
USER = os.getenv("DB_USER", "your_db_user")
PASS = os.getenv("DB_PASSWORD", "")
DATABASE = os.getenv("DB_NAME", "workout_db")


def get_db_connection():
    """Create and return a new PyMySQL database connection."""
    return pymysql.connect(
        host=HOST,
        port=PORT,
        user=USER,
        password=PASS,
        database=DATABASE,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )
