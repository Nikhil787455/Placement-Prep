from pydantic import BaseModel, EmailStr, Field

class UserBase(BaseModel):
    name: str = Field(..., example='Asha Kumar')
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class TokenUser(BaseModel):
    id: int | None = None
    name: str
    email: EmailStr
    role: str | None = None

class Token(BaseModel):
    access_token: str
    token_type: str = 'bearer'
    user: TokenUser | None = None

class TokenData(BaseModel):
    user_id: int | None = None
    email: str | None = None
