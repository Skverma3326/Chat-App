from pydantic import BaseModel
from pydantic import field_validator
from datetime import datetime


class ChatRequest(BaseModel):
    sender_id: str
    receiver_id: str
    text: str

    @field_validator("sender_id", "receiver_id", "text")
    @classmethod
    def not_empty(cls, value: str):
        if not value or not value.strip():
            raise ValueError("field cannot be empty")
        return value.strip()


class ChatResponsePayload(BaseModel):
    id: str
    sender_id: str
    receiver_id: str
    room_id: str
    text: str
    created_at: datetime


class ChatResponse(BaseModel):
    success: bool
    result: ChatResponsePayload

class GetChat(BaseModel):
    sender_id: str
    receiver_id: str
