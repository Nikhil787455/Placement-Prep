from pydantic import BaseModel, Field
from typing import List, Dict

class SubjectContentResponse(BaseModel):
    id: int
    subject: str
    unit: str
    title: str
    overview: str
    topics: List[str]
    definitions: List[Dict[str, str]]
    formulas: List[Dict[str, str]]
    interview_questions: List[Dict[str, str]]
    revision_notes: str
    practice_prompts: List[str]
    supplemental_links: List[Dict[str, str]]
    detailed_sections: List[Dict[str, str]] = Field(default_factory=list)

    class Config:
        from_attributes = True
