import json
from sqlalchemy.orm import Session
from . import models, schemas
from .google_integration import create_google_form_draft
from .emailer import send_approval_email


def create_survey(db: Session, payload: schemas.SurveyCreate) -> models.SurveyModel:
	if not payload.questions:
		raise ValueError("At least one question is required")
	questions_json = json.dumps([q.dict() for q in payload.questions])
	form_info = create_google_form_draft(payload.title, [q.dict() for q in payload.questions])
	survey = models.SurveyModel(
		title=payload.title,
		questions_json=questions_json,
		status="draft",
		form_id=form_info.get("form_id"),
		form_url=form_info.get("form_url"),
	)
	db.add(survey)
	db.commit()
	db.refresh(survey)
	return survey


def list_surveys(db: Session):
	return db.query(models.SurveyModel).order_by(models.SurveyModel.created_at.desc()).all()


def get_survey(db: Session, survey_id: int):
	return db.query(models.SurveyModel).filter(models.SurveyModel.id == survey_id).first()


def approve_survey(db: Session, survey_id: int):
	survey = get_survey(db, survey_id)
	if not survey:
		raise FileNotFoundError("Survey not found")
	if survey.status != "draft":
		raise ValueError("Only draft surveys can be approved")
	survey.status = "approved"
	db.commit()
	db.refresh(survey)
	send_approval_email(survey)
	return survey


def delete_survey(db: Session, survey_id: int):
	survey = get_survey(db, survey_id)
	if not survey:
		raise FileNotFoundError("Survey not found")
	db.delete(survey)
	db.commit()
	return survey




