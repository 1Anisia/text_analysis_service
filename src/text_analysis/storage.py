import sqlite3
import uuid
from datetime import datetime


DB_PATH = "tasks.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # чтобы получать строки как словари
    return conn


def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id          TEXT PRIMARY KEY,
            text        TEXT NOT NULL,
            status      TEXT NOT NULL,
            language    TEXT,
            sentiment   TEXT,
            keywords    TEXT,
            summary     TEXT,
            created_at  TEXT NOT NULL,
            updated_at  TEXT
        )
    """)
    conn.commit()
    conn.close()


def create_task(text: str) -> str:
    task_id = str(uuid.uuid4())
    now = datetime.utcnow().isoformat()
    conn = get_connection()
    conn.execute(
        "INSERT INTO tasks (id, text, status, created_at) VALUES (?, ?, ?, ?)",
        (task_id, text, "pending", now)
    )
    conn.commit()
    conn.close()
    return task_id


def get_task(task_id: str) -> dict | None:
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM tasks WHERE id = ?", (task_id,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def get_all_tasks() -> list[dict]:
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM tasks ORDER BY created_at DESC"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def update_task_result(task_id: str, language: str, sentiment: str,
                       keywords: str, summary: str):
    now = datetime.utcnow().isoformat()
    conn = get_connection()
    conn.execute("""
        UPDATE tasks
        SET status = 'done',
            language = ?,
            sentiment = ?,
            keywords = ?,
            summary = ?,
            updated_at = ?
        WHERE id = ?
    """, (language, sentiment, keywords, summary, now, task_id))
    conn.commit()
    conn.close()


def update_task_status(task_id: str, status: str):
    now = datetime.utcnow().isoformat()
    conn = get_connection()
    conn.execute(
        "UPDATE tasks SET status = ?, updated_at = ? WHERE id = ?",
        (status, now, task_id)
    )
    conn.commit()
    conn.close()


def get_pending_tasks() -> list[dict]:
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM tasks WHERE status = 'pending'"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]