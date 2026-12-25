
import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "agentwatch.db"


def get_connection():

    return sqlite3.connect(DB_PATH)


def initialize_db():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS execution_logs (

                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                tool_name TEXT,
                input_data TEXT,
                status TEXT,
                output TEXT,
                error TEXT,
                duration REAL

            )
        """)


def save_log(log):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO execution_logs
            (timestamp, tool_name, input_data, status,
             output, error, duration)

            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (

            log["timestamp"],
            log["tool_name"],
            json.dumps(log["input"], default=str),
            log["status"],
            json.dumps(log["output"], default=str),
            log["error"],
            log["duration"]

        ))


def fetch_logs(limit=100):

    with get_connection() as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM execution_logs
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

    return [dict(row) for row in rows]
