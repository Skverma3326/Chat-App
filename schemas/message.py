from pydantic import BaseModel
from datetime import datetime


class ChatRequest(BaseModel):
    sender_id: str
    receiver_id:str
    text: str


class ChatResponsePayload(BaseModel):
    id: int
    sender_id: str
    receiver_id:str
    room_id: str
    text: str
    created_at: datetime


class ChatResponse(BaseModel):
    success: bool
    result: ChatResponsePayload

class GetChat(BaseModel):
    sender_id: str
    receiver_id:str