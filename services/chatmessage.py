from fastapi import HTTPException
import uuid
from chatbackend.schemas.message import ChatRequest,GetChat
from datetime import datetime
from chatbackend.models.chatmessage import Message
from sqlalchemy.orm import Session
from chatbackend.db.db import get_db
from fastapi import Depends


def success_response(data):
    return {
        "status": "success",
        "data": data,
        "error": None
    }


def error_response(code, message):
    return {
        "status": "error",
        "data": None,
        "error": {
            "code": code,
            "message": message
        }
    }

def send_chat_msg(req:ChatRequest,db:Session=Depends(get_db)):
    room_id = "_".join(sorted([str(req.sender_id), str(req.receiver_id)]))
    msg =Message(
        id=str(uuid.uuid4()),
        sender_id=req.sender_id,
        receiver_id=req.receiver_id,
        room_id=room_id,
        text=req.text,
        created_at=datetime.utcnow()
    )

    db.add(msg)
    db.commit()
    db.refresh(msg)

    return success_response(msg)


from sqlalchemy.orm import Session
from chatbackend.models.chatmessage import Message


def get_chat(
    sender_id,
    receiver_id,
    db: Session,
    page=1,
    limit=10
):

    room_id = "_".join(
        sorted([
            str(sender_id),
            str(receiver_id)
        ])
    )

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
            "messages": [
                {
                    "id": msg.id,
                    "sender_id": msg.sender_id,
                    "receiver_id": msg.receiver_id,
                    "room_id": msg.room_id,
                    "text": msg.text,
                    "created_at": msg.created_at.isoformat()
                }
                for msg in messages
            ],
            "page": page,
            "limit": limit,
            "total_count": total
        },
        "error": None
    }
        