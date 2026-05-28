from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.chat import ChatHistory
from app.models.interview import InterviewSession
from app.models.resume import ResumeUpload
from app.models.user import User

router = APIRouter(prefix='/history', tags=['history'])


@router.get('/')
def database_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resumes = (
        db.query(ResumeUpload)
        .filter(ResumeUpload.user_id == current_user.id)
        .order_by(ResumeUpload.uploaded_at.desc())
        .limit(25)
        .all()
    )
    interviews = (
        db.query(InterviewSession)
        .filter(InterviewSession.user_id == current_user.id)
        .order_by(InterviewSession.created_at.desc())
        .limit(25)
        .all()
    )
    chats = (
        db.query(ChatHistory)
        .filter(ChatHistory.user_id == current_user.id)
        .order_by(ChatHistory.created_at.desc())
        .limit(50)
        .all()
    )

    return {
        'user': {
            'id': current_user.id,
            'name': current_user.name,
            'email': current_user.email,
            'role': current_user.role,
            'created_at': current_user.created_at
        },
        'tables': {
            'users': 1,
            'resumes': len(resumes),
            'interview_sessions': len(interviews),
            'chat_history': len(chats)
        },
        'resumes': [
            {
                'id': item.id,
                'file_name': item.file_name,
                'file_type': item.file_type,
                'role_selected': item.role_selected,
                'score': item.score,
                'skills': item.skills or [],
                'keywords': item.keywords or [],
                'suggestions': item.suggestions or {},
                'uploaded_at': item.uploaded_at
            }
            for item in resumes
        ],
        'interviews': [
            {
                'id': item.id,
                'role': item.role,
                'score': item.score,
                'feedback': item.feedback,
                'strengths': item.strengths or {},
                'weaknesses': item.weaknesses or {},
                'improvement_areas': item.improvement_areas or {},
                'transcript': item.transcript or [],
                'created_at': item.created_at
            }
            for item in interviews
        ],
        'chats': [
            {
                'id': item.id,
                'query': item.query,
                'response': item.response,
                'sources': item.sources or [],
                'created_at': item.created_at
            }
            for item in chats
        ]
    }
