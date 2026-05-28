from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_optional_current_user
from app.models.chat import ChatHistory
from app.models.user import User
from app.services.chatbot import answer_query
from app.schemas.chat import ChatHistoryResponse, ChatQuery, ChatResponse

router = APIRouter(prefix='/chat', tags=['chat'])

@router.post('/ask', response_model=ChatResponse)
def ask(
    request: ChatQuery,
    db: Session = Depends(get_db),
    current_user: User | None = Depends(get_optional_current_user)
):
    result = answer_query(request.query)
    response = {
        'query': request.query,
        'response': result['response'],
        'sources': result.get('sources') or None
    }
    db.add(ChatHistory(
        user_id=current_user.id if current_user else None,
        query=response['query'],
        response=response['response'],
        sources=response['sources']
    ))
    db.commit()
    return response


@router.get('/history', response_model=list[ChatHistoryResponse])
def chat_history(
    db: Session = Depends(get_db),
    current_user: User | None = Depends(get_optional_current_user)
):
    user_id = current_user.id if current_user else None
    query = db.query(ChatHistory)
    if user_id:
        query = query.filter(ChatHistory.user_id == user_id)
    else:
        query = query.filter(ChatHistory.user_id.is_(None))
    return query.order_by(ChatHistory.created_at.desc()).limit(50).all()
