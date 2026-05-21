# backend/models.py
from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from backend.database import Base
from sqlalchemy.sql import func
from sqlalchemy import ForeignKey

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

class GmailAccounts(Base):
    __tablename__ = "gmail_accounts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    access_token = Column(String, nullable=False)
    refresh_token = Column(String, nullable=False)
    token_expiry = Column(TIMESTAMP(timezone=True), nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now())

class EmailSummaries(Base):
    __tablename__ = "email_summaries"

    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(Integer, ForeignKey("emails.id"), nullable=False)
    summary_text = Column(Text, nullable=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

class EmailClassifications(Base):
    __tablename__ = "email_classifications"

    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(Integer, ForeignKey("emails.id"), nullable=False)
    category = Column(String, nullable=True)
    confidence_score = Column(String, nullable=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

class AiDrafts(Base):
    __tablename__ = "ai_drafts"

    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(Integer, ForeignKey("emails.id"), nullable=False)
    draft_text = Column(Text, nullable=True)
    status = Column(String, default="pending")  # pending, approved, sent
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())