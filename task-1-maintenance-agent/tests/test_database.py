import sqlite3
import pytest

from database import (
    get_all_complaints,
    initialize_database,
    insert_complaint,
)
from models import MaintenanceClassification


def test_database_insert_and_retrieve(tmp_path):
    database_path = tmp_path / "test_maintenance.db"
    initialize_database(database_path)

    classification = MaintenanceClassification(
        complaint="Conveyor belt is making noise",
        category="Mechanical",
        priority="Medium",
    )

    record_id = insert_complaint(classification, database_path)
    records = get_all_complaints(database_path)

    assert record_id == 1
    assert len(records) == 1
    assert records[0]["complaint"] == "Conveyor belt is making noise"
    assert records[0]["category"] == "Mechanical"
    assert records[0]["priority"] == "Medium"
    assert records[0]["created_at"] is not None


def test_database_table_creation(tmp_path):
    database_path = tmp_path / "test_maintenance.db"
    initialize_database(database_path)

    with sqlite3.connect(database_path) as connection:
        result = connection.execute(
            """
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='maintenance_complaints'
            """
        ).fetchone()

    assert result is not None


def test_invalid_classification_type(tmp_path):
    database_path = tmp_path / "test_maintenance.db"
    initialize_database(database_path)

    with pytest.raises(TypeError):
        insert_complaint({"complaint": "invalid"}, database_path)
