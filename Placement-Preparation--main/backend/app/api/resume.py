import shutil
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.api.deps import get_current_user, get_db
from app.models.resume import ResumeUpload as ResumeUploadModel
from app.models.user import User
from app.services.resume_parser import extract_resume_text, extract_sections, build_resume_insights
from app.services.resume_store import remember_resume
from app.schemas.resume import ResumeUploadResponse
from pathlib import Path
from uuid import uuid4

router = APIRouter(prefix='/resume', tags=['resume'])
UPLOAD_DIR = Path(__file__).resolve().parents[1] / 'uploads'
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@router.post('/upload', response_model=ResumeUploadResponse)
def upload_resume(
    file: UploadFile = File(...),
    role: str = Form('SDE'),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    file_path = UPLOAD_DIR / f"{uuid4().hex}_{file.filename}"
    with open(file_path, 'wb') as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        text = extract_resume_text(str(file_path), file.content_type or '')
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    if not text.strip():
        raise HTTPException(status_code=400, detail='Could not extract readable text from this resume. Try a text-based PDF, DOCX, or TXT file.')

    parsed = extract_sections(text)
    insights = build_resume_insights(parsed, role)
    suggestions = {
        'strengths': insights['strengths'],
        'weaknesses': insights['weaknesses'],
        'missing_skills': insights['missing_skills'],
        'learning_roadmap': insights['learning_roadmap'],
        'ats_improvement': insights['ats_improvement'],
        'score_breakdown': insights['score_breakdown'],
        'matched_keywords': insights['matched_keywords']
    }
    resume = ResumeUploadModel(
        user_id=current_user.id,
        file_name=file.filename,
        file_type=file.content_type or 'application/octet-stream',
        parsed_text=text,
        skills=parsed['skills'],
        education=parsed['education'],
        projects=parsed['projects'],
        experience=parsed['experience'],
        certifications=parsed['certifications'],
        keywords=parsed['keywords'],
        role_selected=role,
        score=insights['job_fit_score'],
        suggestions=suggestions
    )
    db.add(resume)
    db.commit()
    db.refresh(resume)
    response = _resume_response(resume)
    remember_resume(response)
    return response

@router.get('/history', response_model=list[ResumeUploadResponse])
def resume_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return (
        db.query(ResumeUploadModel)
        .filter(ResumeUploadModel.user_id == current_user.id)
        .order_by(ResumeUploadModel.uploaded_at.desc())
        .all()
    )


def _resume_response(resume: ResumeUploadModel) -> dict:
    return {
        'id': resume.id,
        'file_name': resume.file_name,
        'file_type': resume.file_type,
        'uploaded_at': resume.uploaded_at,
        'skills': resume.skills,
        'education': resume.education,
        'projects': resume.projects,
        'experience': resume.experience,
        'certifications': resume.certifications,
        'keywords': resume.keywords,
        'role_selected': resume.role_selected,
        'score': resume.score,
        'suggestions': resume.suggestions
    }
