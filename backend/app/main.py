from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, get_db


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Google Forms Creation & Review System", version="1.0.0")

app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
	return {"status": "ok"}


@app.post("/surveys", response_model=schemas.Survey)
def create_survey(payload: schemas.SurveyCreate, db: Session = Depends(get_db)):
	try:
		return crud.create_survey(db, payload)
	except ValueError as ve:
		raise HTTPException(status_code=400, detail=str(ve))


@app.get("/surveys", response_model=List[schemas.Survey])
def list_surveys(db: Session = Depends(get_db)):
	return crud.list_surveys(db)


@app.get("/surveys/{survey_id}", response_model=schemas.Survey)
def get_survey(survey_id: int, db: Session = Depends(get_db)):
	survey = crud.get_survey(db, survey_id)
	if not survey:
		raise HTTPException(status_code=404, detail="Survey not found")
	return survey


@app.post("/surveys/{survey_id}/approve", response_model=schemas.Survey)
def approve_survey(survey_id: int, db: Session = Depends(get_db)):
	try:
		return crud.approve_survey(db, survey_id)
	except ValueError as ve:
		raise HTTPException(status_code=400, detail=str(ve))
	except FileNotFoundError as fe:
		raise HTTPException(status_code=404, detail=str(fe))


@app.delete("/surveys/{survey_id}", response_model=schemas.Survey)
def delete_survey(survey_id: int, db: Session = Depends(get_db)):
	try:
		return crud.delete_survey(db, survey_id)
	except FileNotFoundError as fe:
		raise HTTPException(status_code=404, detail=str(fe))




