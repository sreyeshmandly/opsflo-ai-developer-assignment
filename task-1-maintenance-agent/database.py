import sqlite3
from pathlib import Path

from models import MaintenanceClassification


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DATABASE_PATH = BASE_DIR / "database" / "maintenance.db"


def get_connection(database_path=DEFAULT_DATABASE_PATH):
    database_path = Path(database_path)
    database_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database(database_path=DEFAULT_DATABASE_PATH):
    connection = get_connection(database_path)

    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()
    finally:
        connection.close()


def insert_complaint(classification, database_path=DEFAULT_DATABASE_PATH):
    if not isinstance(classification, MaintenanceClassification):
        raise TypeError(
            "classification must be a MaintenanceClassification object."
        )

    connection = get_connection(database_path)

    try:
        cursor = connection.execute(
            """
            INSERT INTO maintenance_complaints
                (complaint, category, priority)
            VALUES (?, ?, ?)
            """,
            (
                classification.complaint,
                classification.category,
                classification.priority,
            ),
        )

        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()


def get_all_complaints(database_path=DEFAULT_DATABASE_PATH):
    connection = get_connection(database_path)

    try:
        rows = connection.execute(
            """
            SELECT id, complaint, category, priority, created_at
            FROM maintenance_complaints
            ORDER BY id DESC
            """
        ).fetchall()

        return [dict(row) for row in rows]
    finally:
        connection.close()
