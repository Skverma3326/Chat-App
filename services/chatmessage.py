from fastapi import HTTPException
import uuid
from schemas.message import ChatRequest,GetChat
from datetime import datetime

message = []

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

def send_chat_msg(req:ChatRequest):
    room_id = "_".join(sorted([str(req.sender_id), str(req.receiver_id)]))
    msg = {
         "id": str(uuid.uuid4()),
        "sender_id": req.sender_id,
        "receiver_id":req.receiver_id,
        "room_id": room_id,
        "text": req.text,
        "created_at": datetime.utcnow().isoformat()
    }

    message.append(msg)

    return success_response(msg)


def get_chat(sender_id,receiver_id,page=1,limit=10):
    result= []
    room_id = "_".join(sorted([str(sender_id), str(receiver_id)]))
    for msg in message:
        if room_id == msg["room_id"]:
            result.append(msg)
    
    result.sort(key=lambda x: x["created_at"])
    total = len(result)

    start = (page-1) * limit
    end = start+limit
    final_result = result[start:end]
    return {
        "status": "success",
        "data": {
            "messages": final_result,
            "page": page,
            "limit": limit,
            "total_count": total
        },
        "error": None
    }
        