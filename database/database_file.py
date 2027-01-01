import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "email_intelligence.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # Table 1 - Emails
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emails (
            email_id TEXT PRIMARY KEY NOT NULL,
            sender TEXT,
            subject TEXT,
            received_at TEXT,
            status TEXT DEFAULT 'processing',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Table 2 - Predictions
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            email_id TEXT NOT NULL UNIQUE,
            spam TEXT NOT NULL,
            priority TEXT,
            category TEXT,
            sentiment TEXT,
            summary TEXT,
            reply_required INTEGER,
            draft_id TEXT,
            processing_time_ms REAL,
            tokens_used INTEGER,

            FOREIGN KEY (email_id)
            REFERENCES emails(email_id)
            ON DELETE CASCADE
        )
    """)

    # Table 3 - Actions
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS actions (
            action_id INTEGER PRIMARY KEY AUTOINCREMENT,
            email_id TEXT NOT NULL,
            action TEXT NOT NULL,
            deadline TEXT,
            status TEXT DEFAULT 'pending',

            FOREIGN KEY (email_id)
            REFERENCES emails(email_id)
            ON DELETE CASCADE
        )
    """)

    # Table 4 - Events
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            event_id INTEGER PRIMARY KEY AUTOINCREMENT,
            email_id TEXT NOT NULL,
            event_name TEXT NOT NULL,
            event_date TEXT,
            event_time TEXT,
            timezone TEXT,
            location TEXT,

            FOREIGN KEY (email_id)
            REFERENCES emails(email_id)
            ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()

def show_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()

    for table in tables:
        print(table[0])

    conn.close()

def check_email_exists(email_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 1 FROM emails
        WHERE email_id = ?
    """, (email_id,))

    result = cursor.fetchone()

    conn.close()

    return result is not None

def insert_email(email_id, sender, subject, received_at):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO emails
            (email_id, sender, subject, received_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(email_id) DO NOTHING
        """, (email_id, sender, subject, received_at))

        inserted = cursor.rowcount == 1
        conn.commit()

        return inserted

    finally:
        conn.close()


if __name__ == "__main__":
    create_tables()

    result = insert_email(
        "abc123",
        "sarah@example.com",
        "Interview Confirmation",
        "2027-01-01 15:00:00"
    )

    print("Inserted:", result)
    print("Exists:", check_email_exists("abc123"))