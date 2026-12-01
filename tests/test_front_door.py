import json
from pathlib import Path
from unittest.mock import MagicMock, patch

import requests

from ingest.front_door import app
from common.internal_auth import INTERNAL_KEY_HEADER, INTERNAL_KEY

test_front_door = app.test_client()

EXAMPLES_DIR = Path(__file__).parent.parent / "examples"
login_example_path = EXAMPLES_DIR / "login_attempt.json"


def fake_router(url, **kwargs):
    if "/decide" in url:
        mocked_judge_response_body = {"decision": "allow", "reason": "allowed", "rule_id": "none"}
        # mocked_judge_response_headers = {INTERNAL_KEY_HEADER: INTERNAL_KEY}
        # TODO: responses shall also contain internal keys within headers
        mocked_judge_response = MagicMock(status_code=200)
        mocked_judge_response.json.return_value = mocked_judge_response_body
        return mocked_judge_response

    if "/log" in url:
        mocked_auditor_response_body = {"status": "logged"}
        mocked_auditor_response = MagicMock(status_code=201)
        mocked_auditor_response.json.return_value = mocked_auditor_response_body
        return mocked_auditor_response

    raise AssertionError(f"unexpected call: {url}")


def judge_down(url, **kwargs):
    if "/decide" in url:
        raise requests.ConnectionError()
    return MagicMock(status_code=200)


def judge_rejects(url, **kwargs):
    if "/decide" in url:
        return MagicMock(status_code=401)
    raise AssertionError(f"unexpected call: {url}")


def test_login_attempt_front_door_failure_closed():
    with patch("ingest.upstream.requests.post", side_effect=judge_down):
        response = test_front_door.post("/events", json=json.loads(login_example_path.read_text()))
        assert response.status_code == 503


def test_login_attempt_front_door_judge_rejects():
    with patch("ingest.upstream.requests.post", side_effect=judge_rejects):
        response = test_front_door.post("/events", json=json.loads(login_example_path.read_text()))
        assert response.status_code == 401


def test_login_attempt_front_door_happy_path():
    with patch("ingest.upstream.requests.post", side_effect=fake_router) as mock:
        response = test_front_door.post("/events", json=json.loads(login_example_path.read_text()))
        assert response.status_code == 200
        assert mock.call_count == 2
