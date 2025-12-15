import sqlite3
from datetime import datetime

DB_NAME = "bmi_data.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    """Create database table if it doesn't exist"""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bmi_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                weight REAL NOT NULL,
                height REAL NOT NULL,
                bmi REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL
            )
        """)
        conn.commit()


def insert_record(username, weight, height, bmi, category):
    """Insert a BMI record"""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO bmi_records (username, weight, height, bmi, category, date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            username,
            weight,
            height,
            bmi,
            category,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        ))
        conn.commit()


def fetch_user_history(username):
    """Fetch BMI history of a user"""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT date, bmi FROM bmi_records
            WHERE username = ?
            ORDER BY date
        """, (username,))
        return cursor.fetchall()
