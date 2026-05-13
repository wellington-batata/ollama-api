from pydantic import BaseModel, Field
from typing import Any

class ChatRequest(BaseModel):
    system_message: str | None = None
    message: str = Field(min_length=1, max_length=4000)

class ChatResponse(BaseModel):
    provider: str
    answer: str

class ServicesResponse(BaseModel):
    provider: str
    result: Any