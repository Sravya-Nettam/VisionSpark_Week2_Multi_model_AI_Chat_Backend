import json
from pathlib import Path


FIXTURE_DIR = Path("fixtures")


def test_valid_fixture():
    data = json.loads(
        (FIXTURE_DIR / "valid_response.json").read_text()
    )
    assert data["response"] == "Hello! How can I help you?"


def test_empty_fixture():
    data = json.loads(
        (FIXTURE_DIR / "empty_response.json").read_text()
    )
    assert data["response"] == ""


def test_exception_fixture():
    data = json.loads(
        (FIXTURE_DIR / "exception_response.json").read_text()
    )
    assert data["error"] == "Simulated provider exception"