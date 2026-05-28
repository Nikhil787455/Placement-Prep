from sqlalchemy import Column, DateTime, Integer, String, Text, JSON
from sqlalchemy.sql import func
from .base import Base

class SubjectContent(Base):
    __tablename__ = 'subject_content'

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String(80), nullable=False)
    unit = Column(String(140), nullable=False)
    title = Column(String(220), nullable=False)
    overview = Column(Text, nullable=False)
    topics = Column(JSON, nullable=False)
    definitions = Column(JSON, nullable=False)
    formulas = Column(JSON, nullable=False)
    interview_questions = Column(JSON, nullable=False)
    revision_notes = Column(Text, nullable=False)
    practice_prompts = Column(JSON, nullable=False)
    supplemental_links = Column(JSON, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
