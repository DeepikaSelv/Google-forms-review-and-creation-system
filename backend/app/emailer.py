import os
import smtplib
from email.message import EmailMessage
from .models import SurveyModel


def send_approval_email(survey: SurveyModel) -> None:
	"""
	Send an email when a survey is approved. Uses SMTP configuration via env vars.

	Required env vars (typical):
	SMTP_HOST, SMTP_PORT, SMTP_USERNAME, SMTP_PASSWORD, SMTP_FROM, SMTP_TO
	If SMTP_TO is not set, no email is sent.
	"""
	recipient = os.getenv("SMTP_TO")
	if not recipient:
		return

	host = os.getenv("SMTP_HOST", "smtp.gmail.com")
	port = int(os.getenv("SMTP_PORT", "587"))
	username = os.getenv("SMTP_USERNAME")
	password = os.getenv("SMTP_PASSWORD")
	sender = os.getenv("SMTP_FROM", username or "no-reply@example.com")

	msg = EmailMessage()
	msg["Subject"] = f"Survey Approved: {survey.title}"
	msg["From"] = sender
	msg["To"] = recipient
	body = (
		f"Your survey '{survey.title}' has been approved.\n\n"
		f"Form Link: {survey.form_url or 'N/A'}\n"
	)
	msg.set_content(body)

	with smtplib.SMTP(host, port, timeout=20) as server:
		server.starttls()
		if username and password:
			server.login(username, password)
		server.send_message(msg)




