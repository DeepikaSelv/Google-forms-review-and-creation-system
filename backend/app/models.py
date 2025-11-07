from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from .database import Base


class SurveyModel(Base):
	__tablename__ = "surveys"

	id = Column(Integer, primary_key=True, index=True)
	title = Column(String(255), nullable=False)
	questions_json = Column(Text, nullable=False)
	status = Column(String(50), nullable=False, default="draft")
	form_id = Column(String(255), nullable=True)
	form_url = Column(String(2048), nullable=True)
	created_at = Column(DateTime(timezone=True), server_default=func.now())
	updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())




