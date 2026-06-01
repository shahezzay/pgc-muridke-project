import sqlite3
import os
from datetime import datetime

# Database file ka path
DB_PATH = os.path.join(os.path.dirname(__file__), "pgc_data.db")  # ✅ Double underscore


def get_connection():
    """Database se connection banao"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Results dict jaisi milein
    return conn


def init_db():
    """
    Pehli baar app chalane par table banao.
    Agar table pehle se hai to kuch nahi hoga.
    """
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            name     TEXT    NOT NULL,
            email    TEXT    NOT NULL,
            program  TEXT,
            message  TEXT    NOT NULL,
            date     TEXT    NOT NULL
        )
    """)
    conn.commit()
    conn.close()
    print("✅ Database ready!")


def save_submission(name, email, program, message):
    """Naya form submission save karo"""
    conn = get_connection()
    conn.execute(
        "INSERT INTO submissions (name, email, program, message, date) VALUES (?, ?, ?, ?, ?)",
        (name, email, program, message, datetime.now().strftime("%d %b %Y – %I:%M %p"))
    )
    conn.commit()
    conn.close()


def get_all_submissions():
    """Saari submissions lao (newest pehle)"""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM submissions ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_submission(sub_id):
    """Ek submission delete karo"""
    conn = get_connection()
    conn.execute("DELETE FROM submissions WHERE id = ?", (sub_id,))
    conn.commit()
    conn.close()