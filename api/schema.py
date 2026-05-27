from pydantic import BaseModel
from typing import Optional, Any

class QueryRequest():
    query: str
    history: Optional[list] = None

class QueryRequest(BaseModel):
    question: Optional[str]
    chat_history: list
    answer: str