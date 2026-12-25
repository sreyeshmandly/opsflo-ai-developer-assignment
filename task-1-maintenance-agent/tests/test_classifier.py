import json
import pytest

from classifier import classify_complaint


class FakeResponse:
    def __init__(self, text):
        self.text = text


class FakeModels:
    def __init__(self, response_text):
        self.response_text = response_text

    def generate_content(self, **kwargs):
        return FakeResponse(self.response_text)


class FakeClient:
    def __init__(self, response_text):
        self.models = FakeModels(response_text)


def test_classification_with_mocked_gemini(monkeypatch):
    monkeypatch.setenv("GEMINI_MODEL", "test-model")

    response = json.dumps({
        "complaint": "Incorrect generated complaint",
        "category": "Electrical",
        "priority": "High",
    })

    result = classify_complaint(
        "Motor wiring is damaged",
        client=FakeClient(response),
    )

    assert result.complaint == "Motor wiring is damaged"
    assert result.category == "Electrical"
    assert result.priority == "High"


def test_empty_complaint():
    with pytest.raises(ValueError, match="cannot be empty"):
        classify_complaint("   ", client=FakeClient("{}"))


def test_invalid_json(monkeypatch):
    monkeypatch.setenv("GEMINI_MODEL", "test-model")

    with pytest.raises(ValueError, match="invalid JSON"):
        classify_complaint(
            "Motor issue",
            client=FakeClient("Not JSON"),
        )


def test_invalid_category(monkeypatch):
    monkeypatch.setenv("GEMINI_MODEL", "test-model")

    response = json.dumps({
        "complaint": "Motor issue",
        "category": "Hydraulic",
        "priority": "High",
    })

    with pytest.raises(ValueError):
        classify_complaint(
            "Motor issue",
            client=FakeClient(response),
        )
