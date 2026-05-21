from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db_session
from backend.models import Emails, AiDrafts, GmailAccounts
from backend.gmail_client import get_gmail_service, create_gmail_draft

router = APIRouter()

@router.post("/send-draft")
def send_draft(email_id: int, user_id: int, db: Session = Depends(get_db_session)):
    # Load AI draft
    draft = db.query(AiDrafts).filter(AiDrafts.email_id == email_id).first()
    if not draft:
        return {"status": "error", "message": "Draft not found"}

    # Load email info
    email = db.query(Emails).filter(Emails.id == email_id).first()
    if not email:
        return {"status": "error", "message": "Email not found"}

    # Load user Gmail tokens
    user_record = db.query(GmailAccounts).filter(GmailAccounts.user_id == user_id).first()
    if not user_record:
        return {"status": "error", "message": "Gmail account not found"}

    user_tokens = {
        "access_token": user_record.access_token,
        "refresh_token": user_record.refresh_token
    }

    service = get_gmail_service(user_tokens)

    # Create Gmail draft
    draft_result = create_gmail_draft(
        service=service,
        to_email=email.sender,
        subject=f"Re: {email.subject}",
        body=draft.draft_text
    )

    if draft_result:
        draft.status = "approved"
        db.commit()
        return {"status": "success", "draft_id": draft_result["id"]}
    else:
        return {"status": "error", "message": "Failed to create Gmail draft"}