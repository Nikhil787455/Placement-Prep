from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user
from app.schemas.auth import UserBase
from app.models.user import User

router = APIRouter(prefix='/users', tags=['users'])

@router.get('/me', response_model=UserBase)
def get_me(current_user: User = Depends(get_current_user)):
    return {'name': current_user.name, 'email': current_user.email}
