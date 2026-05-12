from datetime import datetime
import uuid

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from chatbackend.models.chatmessage import Message
from chatbackend.schemas.message import ChatRequest


def success_response(data):
    return {
        "status": "success",
        "data": data,
        "error": None
    }



def build_room_id(sender_id: str, receiver_id: str) -> str:
    return "_".join(sorted([str(sender_id), str(receiver_id)]))


def serialize_message(msg: Message) -> dict:
    return {
        "id": msg.id,
        "sender_id": msg.sender_id,
        "receiver_id": msg.receiver_id,
        "room_id": msg.room_id,
        "text": msg.text,
        "created_at": msg.created_at.isoformat()
    }


def build_realtime_message(msg: Message) -> dict:
    return {
        "id": msg.id,
        "sender_id": msg.sender_id,
        "receiver_id": msg.receiver_id,
        "room_id": msg.room_id,
        "text": msg.text,
        "timestamp": msg.created_at.isoformat()
    }


def create_chat_message(req: ChatRequest, db: Session) -> Message:
    msg = Message(
        id=str(uuid.uuid4()),
        sender_id=req.sender_id,
        receiver_id=req.receiver_id,
        room_id=build_room_id(req.sender_id, req.receiver_id),
        text=req.text,
        created_at=datetime.utcnow()
    )

    try:
        db.add(msg)
        db.commit()
        db.refresh(msg)
    except SQLAlchemyError:
        db.rollback()
        raise

    return msg


def send_chat_msg(req: ChatRequest, db: Session) -> dict:
    msg = create_chat_message(req, db)
    return success_response(serialize_message(msg))


def get_chat(
    sender_id: str,
    receiver_id: str,
    db: Session,
    page: int = 1,
    limit: int = 10
) -> dict:
    room_id = build_room_id(sender_id, receiver_id)

    offset = (page - 1) * limit

    messages = (
        db.query(Message)
        .filter(Message.room_id == room_id)
        .order_by(Message.created_at.asc())
        .offset(offset)
        .limit(limit)
        .all()
    )

    total = (
        db.query(Message)
        .filter(Message.room_id == room_id)
        .count()
    )

    return {
        "status": "success",
        "data": {
            "messages": [serialize_message(msg) for msg in messages],
            "page": page,
            "limit": limit,
            "total_count": total
        },
        "error": None
    }
