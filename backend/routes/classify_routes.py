from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db_session
from backend.models import Emails, EmailClassifications
from backend.ai_utils import classify_email

router = APIRouter()

@router.post("/classify-emails")
def classify_emails(user_id: int, db: Session = Depends(get_db_session)):
    emails = db.query(Emails).filter(Emails.user_id == user_id).all()
    classifications_created = 0

    for email in emails:
        # Skip if already classified
        exists = db.query(EmailClassifications).filter(EmailClassifications.email_id == email.id).first()
        if exists:
            continue

        result = classify_email(email.body or email.subject or "")
        classification = EmailClassifications(
            email_id=email.id,
            category=result.get("category", "Other"),
            confidence_score=result.get("confidence", "Low")
        )
        db.add(classification)
        classifications_created += 1

    db.commit()
    return {"status": "success", "classifications_created": classifications_created}