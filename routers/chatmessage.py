import json
from datetime import datetime
from fastapi import Depends
from fastapi import HTTPException, APIRouter, Query, WebSocket,WebSocketDisconnect
from chatbackend.schemas.message import ChatRequest
from chatbackend.services.chatmessage import send_chat_msg, get_chat
from chatbackend.services.websocket_manager import manager
from sqlalchemy.orm import Session
from chatbackend.db.db import get_db
from fastapi import Depends

router = APIRouter()

# @router.post("/send_message")
# def send_message(req: ChatRequest):
#     if not req.text or not req.text.strip():
#         raise HTTPException(400, "Message cannot be empty")
#     room_id = "_".join(sorted([str(req.sender_id), str(req.receiver_id)]))
#     response = send_chat_msg(req)
    
#     manager.broadcast(room_id,req.text)
#     return response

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
async def websocket_endpoint(websocket: WebSocket, room_id: str,db: Session = Depends(get_db)):
    await manager.connect(room_id, websocket)

    try:
        while True:
            data = await websocket.receive_text()
            parsed = json.loads(data)

            # save message
            send_chat_msg(ChatRequest(**parsed),db)
            message_payload = {
                "sender_id": parsed["sender_id"],
                "receiver_id": parsed["receiver_id"],
                "text": parsed["text"],
                "timestamp": datetime.utcnow().isoformat()
            }

            # broadcast
            await manager.broadcast(room_id, json.dumps(message_payload))

    except WebSocketDisconnect:
        manager.disconnect(room_id, websocket)