import os
import tempfile
import pytest
from fastapi.testclient import TestClient

os.environ["SURVEY_DB_PATH"] = os.path.join(tempfile.gettempdir(), "test_survey.db")

from app.main import app  # noqa: E402

client = TestClient(app)


def test_create_survey_and_list():
	payload = {
		"title": "Customer Feedback",
		"questions": [
			{"text": "How satisfied are you?", "type": "multiple_choice", "options": ["Good", "Okay", "Bad"]}
		]
	}
	r = client.post("/surveys", json=payload)
	assert r.status_code == 200, r.text
	created = r.json()
	assert created["status"] == "draft"
	assert created["form_id"]

	r2 = client.get("/surveys")
	assert r2.status_code == 200
	items = r2.json()
	assert len(items) >= 1


def test_invalid_question_validation():
	bad_payload = {"title": "Bad", "questions": [{"text": "Choose", "type": "multiple_choice", "options": ["One"]}]}
	r = client.post("/surveys", json=bad_payload)
	assert r.status_code == 400


def test_approve_and_invalid_transition():
	payload = {
		"title": "NPS",
		"questions": [{"text": "Rate 0-10", "type": "short_answer"}]
	}
	create = client.post("/surveys", json=payload)
	assert create.status_code == 200
	survey = create.json()
	id_ = survey["id"]

	approve = client.post(f"/surveys/{id_}/approve")
	assert approve.status_code == 200
	assert approve.json()["status"] == "approved"

	# Approving again should fail
	approve_again = client.post(f"/surveys/{id_}/approve")
	assert approve_again.status_code == 400




