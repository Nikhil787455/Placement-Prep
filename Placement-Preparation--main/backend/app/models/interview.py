from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, JSON
from sqlalchemy.sql import func
from .base import Base

class InterviewSession(Base):
    __tablename__ = 'interview_sessions'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    role = Column(String(120), nullable=False)
    transcript = Column(JSON, nullable=False)
    score = Column(Integer, nullable=False, default=0)
    feedback = Column(Text, nullable=True)
    strengths = Column(JSON, nullable=True)
    weaknesses = Column(JSON, nullable=True)
    improvement_areas = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
