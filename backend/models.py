# backend/models.py
from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from backend.database import Base
from sqlalchemy.sql import func

class Emails(Base):
    __tablename__ = "emails"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    gmail_message_id = Column(String, unique=True, nullable=False)
    sender = Column(String, nullable=True)
    subject = Column(String, nullable=True)
    body = Column(Text, nullable=True)
    date = Column(TIMESTAMP, nullable=True)
    fetched_at = Column(TIMESTAMP(timezone=True), server_default=func.now())