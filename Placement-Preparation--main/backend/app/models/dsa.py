from sqlalchemy import Column, DateTime, Integer, String, Text, JSON, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base

class DSAQuestion(Base):
    __tablename__ = 'dsa_questions'

    id = Column(Integer, primary_key=True, index=True)
    slug = Column(String(140), unique=True, index=True, nullable=False)
    title = Column(String(220), nullable=False)
    topic = Column(String(80), nullable=False)
    difficulty = Column(String(30), nullable=False)
    statement = Column(Text, nullable=False)
    examples = Column(JSON, nullable=False)
    constraints = Column(Text, nullable=False)
    hints = Column(JSON, nullable=False)
    solution = Column(Text, nullable=False)
    sample_code = Column(Text, nullable=False)
    tags = Column(JSON, nullable=False)
    created_by = Column(Integer, ForeignKey('users.id'), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
