import json

from fastapi import APIRouter, Depends, Query, WebSocket, WebSocketDisconnect
from pydantic import ValidationError
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from chatbackend.db.db import get_db
from chatbackend.schemas.message import ChatRequest
from chatbackend.services.chatmessage import (
    build_realtime_message,
    build_room_id,
    create_chat_message,
    get_chat,
)
from chatbackend.services.websocket_manager import manager
from chatbackend.workers.notification_task import (
    send_notification_task
)

router = APIRouter()


@router.get("/get_message")
def get_messages(
    sender_id: str,
    receiver_id: str,
    page: int = Query(1, gt=0),
    limit: int = Query(10, gt=0, le=100),
    db: Session = Depends(get_db)
):

    return get_chat(
        sender_id,
        receiver_id,
        db,
        page,
        limit
    )

@router.websocket("/ws/{room_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    room_id: str,
    db: Session = Depends(get_db)
):
    await manager.connect(room_id, websocket)

    try:
        while True:
            try:
                data = await websocket.receive_text()
                parsed = json.loads(data)
                chat_request = ChatRequest(**parsed)
            except json.JSONDecodeError:
                await websocket.send_json({"error": "Invalid JSON payload"})
                continue
            except ValidationError as exc:
                await websocket.send_json({"error": exc.errors()})
                continue

            expected_room_id = build_room_id(
                chat_request.sender_id,
                chat_request.receiver_id
            )

            if room_id != expected_room_id:
                await websocket.send_json({
                    "error": "room_id does not match sender_id and receiver_id",
                    "expected_room_id": expected_room_id
                })
                continue

            try:
                msg = create_chat_message(chat_request, db)
            except SQLAlchemyError:
                await websocket.send_json({"error": "Could not save message"})
                continue

            message_payload = build_realtime_message(msg)

            await manager.broadcast(room_id, json.dumps(message_payload))
            send_notification_task.delay(
                msg.sender_id,
                msg.receiver_id,
                msg.text
            )

    except WebSocketDisconnect:
        manager.disconnect(room_id, websocket)
