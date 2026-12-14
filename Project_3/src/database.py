import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "bakewise.db"


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS business_data (
                category TEXT NOT NULL,
                record_key TEXT NOT NULL,
                payload TEXT NOT NULL,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (category, record_key)
            )
        """)


def save_record(category, record_key, data):
    initialize_database()

    with connect() as conn:
        conn.execute("""
            INSERT INTO business_data
                (category, record_key, payload)
            VALUES (?, ?, ?)
            ON CONFLICT(category, record_key)
            DO UPDATE SET
                payload = excluded.payload,
                updated_at = CURRENT_TIMESTAMP
        """, (
            category,
            record_key,
            json.dumps(data, default=str),
        ))


def load_record(category, record_key):
    initialize_database()

    with connect() as conn:
        row = conn.execute("""
            SELECT payload
            FROM business_data
            WHERE category = ? AND record_key = ?
        """, (category, record_key)).fetchone()

    return json.loads(row[0]) if row else None


def load_records(category):
    initialize_database()

    with connect() as conn:
        rows = conn.execute("""
            SELECT payload
            FROM business_data
            WHERE category = ?
            ORDER BY record_key
        """, (category,)).fetchall()

    return [json.loads(row[0]) for row in rows]


def delete_record(category, record_key):
    initialize_database()

    with connect() as conn:
        conn.execute("""
            DELETE FROM business_data
            WHERE category = ? AND record_key = ?
        """, (category, record_key))


def get_dataset_id(df):
    import hashlib

    return hashlib.sha256(
        df.to_csv(index=False).encode()
    ).hexdigest()
