from pydantic import BaseModel
from typing import Optional

from core.config import settings


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    new_session: bool = False
    max_iterations: int = settings.MAX_ITERATIONS
    
class ChatResponse(BaseModel):
    answer: str
    session_id: str
    score: int
    history: list[str]