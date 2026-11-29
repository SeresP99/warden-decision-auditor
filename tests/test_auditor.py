import json
from pathlib import Path
from audit.auditor import app
from common.internal_auth import INTERNAL_KEY_HEADER, INTERNAL_KEY

EXAMPLES_DIR = Path(__file__).parent.parent / "examples"
login_deny_example_path = EXAMPLES_DIR / "login_attempt.json"
login_allow_example_path = EXAMPLES_DIR / "login_allow.json"
test_auditor = app.test_client()

def test_no_internal_key():
    payload = json.loads(login_allow_example_path.read_text())
    response = test_auditor.post("/log", json=payload)
    response_body = response.get_json()
    assert response.status_code == 401
    assert response_body["status"] == "invalid_internal_key"

def test_wrong_internal_key():
    payload = json.loads(login_allow_example_path.read_text())
    headers = {INTERNAL_KEY_HEADER: "wrong"}
    response = test_auditor.post("/log", json=payload, headers=headers)
    response_body = response.get_json()
    assert response.status_code == 401
    assert response_body["status"] == "invalid_internal_key"

def test_correct_internal_key():
    payload = json.loads(login_allow_example_path.read_text())
    headers = {INTERNAL_KEY_HEADER: INTERNAL_KEY}
    response = test_auditor.post("/log", json=payload, headers=headers)
    response_body = response.get_json()
    assert response.status_code == 201
    assert response_body["status"] == "logged"