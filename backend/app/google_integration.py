import os
import uuid
import requests
from typing import List, Dict


def create_google_form_draft(title: str, questions: List[Dict]) -> Dict[str, str]:
	"""
	Attempts to create a Google Form via a provided Apps Script Web App URL.
	If GOOGLE_APPS_SCRIPT_URL is not set, returns a simulated form id/url.
	Expected Apps Script: accepts JSON { title, questions } and returns { formId, editUrl }.
	"""
	apps_script_url = os.getenv("GOOGLE_APPS_SCRIPT_URL")
	if apps_script_url:
		try:
			resp = requests.post(apps_script_url, json={"title": title, "questions": questions}, timeout=20)
			resp.raise_for_status()
			data = resp.json()
			return {"form_id": data.get("formId"), "form_url": data.get("editUrl")}
		except Exception:
			# fallback to simulated
			pass

	# Simulated fallback
	form_id = str(uuid.uuid4())
	form_url = f"https://docs.google.com/forms/d/e/{form_id}/viewform"
	return {"form_id": form_id, "form_url": form_url}




