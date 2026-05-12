from fastapi import FastAPI, WebSocket
from chatbackend.routers.chatmessage import router as chatmessage_router
from chatbackend.routers.user import router as user_router

app = FastAPI()

app.include_router(chatmessage_router)
app.include_router(user_router, prefix="/user", tags=["User"])

