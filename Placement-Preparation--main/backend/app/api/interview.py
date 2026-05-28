from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.api.deps import get_current_user, get_db
from app.models.interview import InterviewSession
from app.models.user import User
from app.services.interview_agent import (
    feedback_from_transcript,
    get_interview_session,
    next_interview_turn,
    score_transcript,
    start_interview_session
)
from app.services.resume_store import get_latest_resume
from app.schemas.interview import InterviewMessage, InterviewSessionResponse

router = APIRouter(prefix='/interview', tags=['interview'])


class InterviewStartRequest(BaseModel):
    role: str
    resume: dict[str, Any] | None = None


class InterviewTurnRequest(BaseModel):
    candidate_response: str


class InterviewSubmitRequest(BaseModel):
    role: str = 'SDE'
    transcript: list[InterviewMessage]
    resume: dict[str, Any] | None = None


@router.post('/start', response_model=dict)
def start_interview(request: InterviewStartRequest, current_user: User = Depends(get_current_user)):
    resume = request.resume or get_latest_resume()
    result = start_interview_session(request.role, resume)
    session = get_interview_session(result['session_id'])
    if session is not None:
        session['user_id'] = current_user.id
    return result


@router.post('/turn', response_model=dict)
def send_response(
    session_id: str,
    request: InterviewTurnRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        session = get_interview_session(session_id)
        if session and session.get('user_id') != current_user.id:
            raise HTTPException(status_code=403, detail='Interview session belongs to another user')
        result = next_interview_turn(session_id, request.candidate_response)
        if result.get('done'):
            session = get_interview_session(session_id)
            if session is not None:
                result['interview_id'] = persist_interview_session(db, current_user, session)
        return result
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.post('/submit', response_model=InterviewSessionResponse)
def submit_interview(
    request: InterviewSubmitRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    transcript_dicts = [message.model_dump() for message in request.transcript]
    score = score_transcript(transcript_dicts)
    feedback = feedback_from_transcript(transcript_dicts, request.role, request.resume or get_latest_resume())
    interview = InterviewSession(
        user_id=current_user.id,
        role=request.role,
        transcript=transcript_dicts,
        score=score,
        feedback=feedback.get('feedback'),
        strengths=feedback.get('strengths'),
        weaknesses=feedback.get('weaknesses'),
        improvement_areas=feedback.get('improvement')
    )
    db.add(interview)
    db.commit()
    db.refresh(interview)
    return interview


@router.get('/history', response_model=list[InterviewSessionResponse])
def interview_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return (
        db.query(InterviewSession)
        .filter(InterviewSession.user_id == current_user.id)
        .order_by(InterviewSession.created_at.desc())
        .all()
    )


@router.get('/session/{session_id}', response_model=dict)
def get_session(session_id: str):
    session = get_interview_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail='Interview session not found')
    return session


def persist_interview_session(db: Session, current_user: User, session: dict[str, Any]) -> int:
    if session.get('db_id'):
        return int(session['db_id'])

    transcript = session.get('transcript') or []
    feedback = feedback_from_transcript(transcript, session.get('role', 'SDE'), session.get('resume') or get_latest_resume())
    interview = InterviewSession(
        user_id=current_user.id,
        role=session.get('role', 'SDE'),
        transcript=transcript,
        score=score_transcript(transcript),
        feedback=feedback.get('feedback'),
        strengths=feedback.get('strengths'),
        weaknesses=feedback.get('weaknesses'),
        improvement_areas=feedback.get('improvement')
    )
    db.add(interview)
    db.commit()
    db.refresh(interview)
    session['db_id'] = interview.id
    return interview.id
