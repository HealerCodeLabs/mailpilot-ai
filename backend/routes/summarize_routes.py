from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db_session
from backend.models import Emails, EmailSummaries
from backend.ai_utils import summarize_email

router = APIRouter()

@router.post("/summarize-emails")
def summarize_emails(user_id: int, db: Session = Depends(get_db_session)):
    emails = db.query(Emails).filter(Emails.user_id == user_id).all()
    summaries_created = 0

    for email in emails:
        # Skip if already summarized
        exists = db.query(EmailSummaries).filter(EmailSummaries.email_id == email.id).first()
        if exists:
            continue

        summary_text = summarize_email(email.body or email.subject or "")
        summary = EmailSummaries(email_id=email.id, summary_text=summary_text)
        db.add(summary)
        summaries_created += 1

    db.commit()
    return {"status": "success", "summaries_created": summaries_created}