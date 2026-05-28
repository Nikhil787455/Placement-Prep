from pydantic import BaseModel
from datetime import datetime
from typing import List, Dict

class ChatQuery(BaseModel):
    query: str
    user_id: int | None = None

class ChatResponse(BaseModel):
    query: str
    response: str
    sources: List[Dict[str, str]] | None = None


class ChatHistoryResponse(ChatResponse):
    id: int
    created_at: datetime | None = None

    class Config:
        from_attributes = True
