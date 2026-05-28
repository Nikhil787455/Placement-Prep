from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user
from app.services.job_matcher import recommend_jobs
from app.models.user import User
from app.schemas.job import JobListingResponse

router = APIRouter(prefix='/jobs', tags=['jobs'])

class JobRecommendationRequest(BaseModel):
    role: str
    resume_skills: list[str]

@router.post('/', response_model=list[dict])
def recommend(request: JobRecommendationRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    resume_data = {'skills': request.resume_skills}
    return recommend_jobs(request.role, resume_data)
