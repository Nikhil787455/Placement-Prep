from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from app.schemas.auth import ForgotPasswordRequest, UserCreate, UserLogin, Token
from app.models.user import User
from app.core.security import create_access_token, verify_password, get_password_hash
from app.api.deps import get_db

router = APIRouter(prefix='/auth', tags=['auth'])

@router.post('/register', response_model=Token)
def register_user(data: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Email already registered')
    user = User(name=data.name, email=data.email, hashed_password=get_password_hash(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    token = create_access_token({'user_id': user.id, 'email': user.email, 'role': user.role})
    return {
        'access_token': token,
        'token_type': 'bearer',
        'user': {'id': user.id, 'name': user.name, 'email': user.email, 'role': user.role}
    }

@router.post('/login', response_model=Token)
def login_user(data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid email or password')
    token = create_access_token({'user_id': user.id, 'email': user.email, 'role': user.role})
    return {
        'access_token': token,
        'token_type': 'bearer',
        'user': {'id': user.id, 'name': user.name, 'email': user.email, 'role': user.role}
    }

@router.post('/forgot-password')
def forgot_password(data: ForgotPasswordRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Email not found')
    return {'message': 'Password reset instructions have been sent to your email.'}
