from sqlalchemy import Column, DateTime, Integer, String, Text, JSON
from sqlalchemy.sql import func
from .base import Base

class JobListing(Base):
    __tablename__ = 'job_listings'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(220), nullable=False)
    company = Column(String(160), nullable=False)
    location = Column(String(120), nullable=False)
    employment_type = Column(String(80), nullable=False)
    experience = Column(String(80), nullable=False)
    skills = Column(JSON, nullable=False)
    description = Column(Text, nullable=False)
    role = Column(String(120), nullable=False)
    posted_at = Column(DateTime(timezone=True), server_default=func.now())
    tags = Column(JSON, nullable=False)
