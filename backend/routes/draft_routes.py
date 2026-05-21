from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db_session
from backend.models import Emails, AiDrafts
from backend.ai_utils import generate_reply_draft

router = APIRouter()

@router.post("/generate-drafts")
def generate_drafts(user_id: int, db: Session = Depends(get_db_session)):
    emails = db.query(Emails).filter(Emails.user_id == user_id).all()
    drafts_created = 0

    for email in emails:
        # Skip if draft already exists
        exists = db.query(AiDrafts).filter(AiDrafts.email_id == email.id).first()
        if exists:
            continue

        draft_text = generate_reply_draft(email.subject or "", email.body or "")
        draft = AiDrafts(email_id=email.id, draft_text=draft_text)
        db.add(draft)
        drafts_created += 1

    db.commit()
    return {"status": "success", "drafts_created": drafts_created}