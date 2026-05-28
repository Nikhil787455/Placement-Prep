from pydantic import BaseModel
from datetime import datetime
from typing import Any, List, Dict

class ResumeUploadResponse(BaseModel):
    id: int
    file_name: str
    file_type: str
    uploaded_at: datetime | None = None
    skills: List[str] | None
    education: List[str] | None
    projects: List[str] | None
    experience: List[str] | None
    certifications: List[str] | None
    keywords: List[str] | None
    role_selected: str | None
    score: int
    suggestions: Dict[str, Any] | None

    class Config:
        from_attributes = True
