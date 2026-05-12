from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, String, Text

from chatbackend.db.db import Base


class User(Base):

    __tablename__ = "user"

    id = Column(String, primary_key=True)
    username = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=False, unique=True)
    password_hash = Column(String, nullable=False)
    display_name = Column(String, nullable=True)
    profile_pic = Column(String, nullable=True)
    status = Column(Text, nullable=True)
    is_online = Column(Boolean, default=False, nullable=False)
    last_seen = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
