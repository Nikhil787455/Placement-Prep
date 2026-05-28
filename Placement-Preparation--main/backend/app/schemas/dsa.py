from pydantic import BaseModel, Field
from typing import List, Dict

class DSAVideoLink(BaseModel):
    title: str
    url: str
    source: str

class DSAQuestionResponse(BaseModel):
    id: int
    slug: str
    title: str
    topic: str
    difficulty: str
    statement: str
    examples: List[Dict[str, str]]
    constraints: str
    hints: List[str]
    solution: str
    sample_code: str
    tags: List[str]
    video_links: List[DSAVideoLink] = Field(default_factory=list)

    class Config:
        from_attributes = True
