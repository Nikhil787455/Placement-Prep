from pydantic import BaseModel
from typing import List, Dict

class JobListingResponse(BaseModel):
    id: int
    title: str
    company: str
    location: str
    employment_type: str
    experience: str
    skills: List[str]
    description: str
    role: str
    tags: List[str]

    class Config:
        from_attributes = True
