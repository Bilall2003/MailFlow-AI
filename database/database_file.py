import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "email_intelligence.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

if __name__ == "__main__":
    conn = get_connection()
    print("Database connected successfully")
    conn.close()