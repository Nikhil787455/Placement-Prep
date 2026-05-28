from pydantic import BaseModel
from datetime import datetime
from typing import Dict, List

class InterviewMessage(BaseModel):
    role: str
    text: str

class InterviewSessionResponse(BaseModel):
    id: int
    role: str
    transcript: List[InterviewMessage]
    score: int
    feedback: str | None
    strengths: Dict[str, str] | None
    weaknesses: Dict[str, str] | None
    improvement_areas: Dict[str, str] | None
    created_at: datetime | None = None

    class Config:
        from_attributes = True
