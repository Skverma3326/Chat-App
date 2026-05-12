from fastapi import APIRouter
from chatbackend.workers.email_tasks import send_email_task

router = APIRouter()

@router.post("/register")
def register_user():

    send_email_task.delay("sunil@gmail.com")

    return {
        "message": "Registration successful"
    }
