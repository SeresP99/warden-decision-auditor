import json
from pathlib import Path
from ingest.front_door import app

test_front_door = app.test_client()

EXAMPLES_DIR = Path(__file__).parent.parent / "examples"
login_example_path = EXAMPLES_DIR / "login_attempt.json"


def test_login_attempt_front_door_failure_closed():
    response = test_front_door.post("/events", json=json.loads(login_example_path.read_text()))
    assert response.status_code == 503


def test_login_attempt_front_door_happy_path():
    response = test_front_door.post("/events", json=json.loads(login_example_path.read_text()))
    assert response.status_code == 200
