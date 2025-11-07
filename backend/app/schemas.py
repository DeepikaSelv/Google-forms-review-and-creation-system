from pydantic import BaseModel, Field, validator, root_validator
from typing import List, Optional, Literal
from datetime import datetime
import json


class Question(BaseModel):
	text: str = Field(..., min_length=1, max_length=2000)
	type: Literal["short_answer", "paragraph", "multiple_choice", "checkboxes"] = "short_answer"
	options: Optional[List[str]] = None

	@validator("options", always=True)
	def validate_options(cls, v, values):
		qtype = values.get("type")
		if qtype in ("multiple_choice", "checkboxes") and (not v or len(v) < 2):
			raise ValueError("Multiple choice/checkboxes must include at least two options")
		if qtype in ("short_answer", "paragraph") and v:
			raise ValueError("Short/paragraph questions should not include options")
		return v


class SurveyBase(BaseModel):
	title: str = Field(..., min_length=1, max_length=255)
	questions: List[Question] = Field(..., min_items=1)


class SurveyCreate(SurveyBase):
	pass


class Survey(SurveyBase):
	id: int
	status: str
	form_id: Optional[str] = None
	form_url: Optional[str] = None
	created_at: datetime
	updated_at: Optional[datetime] = None

	class Config:
		orm_mode = True

	@root_validator(pre=True)
	def parse_questions_json(cls, values):
		"""Convert questions_json from database to questions list"""
		if isinstance(values, dict):
			# Already a dict (from manual conversion)
			return values
		# It's a SQLAlchemy model object
		if hasattr(values, 'questions_json'):
			questions_data = json.loads(values.questions_json)
			questions = [Question(**q) for q in questions_data]
			return {
				'id': values.id,
				'title': values.title,
				'questions': questions,
				'status': values.status,
				'form_id': values.form_id,
				'form_url': values.form_url,
				'created_at': values.created_at,
				'updated_at': values.updated_at,
			}
		return values




