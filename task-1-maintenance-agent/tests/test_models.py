import pytest
from pydantic import ValidationError

from models import MaintenanceClassification


def test_valid_classification():
    result = MaintenanceClassification(
        complaint="Motor wiring is damaged",
        category="Electrical",
        priority="High",
    )
    assert result.category == "Electrical"
    assert result.priority == "High"


def test_unknown_category():
    result = MaintenanceClassification(
        complaint="Something is wrong",
        category="Unknown",
        priority="Low",
    )
    assert result.category == "Unknown"


def test_invalid_category():
    with pytest.raises(ValidationError):
        MaintenanceClassification(
            complaint="Motor issue",
            category="Hydraulic",
            priority="High",
        )


def test_invalid_priority():
    with pytest.raises(ValidationError):
        MaintenanceClassification(
            complaint="Motor issue",
            category="Mechanical",
            priority="Critical",
        )


def test_empty_complaint():
    with pytest.raises(ValidationError):
        MaintenanceClassification(
            complaint="",
            category="Unknown",
            priority="Low",
        )
