from sqlalchemy import Column, String, Text, DateTime
from chatbackend.db.db import Base
from datetime import datetime, timezone

class Message(Base):

    __tablename__ = "messages"

    id = Column(String, primary_key=True)
    sender_id = Column(String, nullable=False)
    receiver_id = Column(String, nullable=False)
    room_id = Column(String, nullable=False)
    text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))