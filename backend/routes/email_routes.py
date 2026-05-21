from fastapi import APIRouter, Depends
from backend.gmail_client import get_gmail_service, fetch_latest_emails
from backend.database import get_db_session
from backend.models import Emails
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/fetch-emails")
def fetch_emails(user_id: int, db: Session = Depends(get_db_session)):
    # Load user OAuth tokens from DB (simplified)
    user_tokens = {
        "access_token": "USER_ACCESS_TOKEN",
        "refresh_token": "USER_REFRESH_TOKEN",
        "client_id": "CLIENT_ID",
        "client_secret": "CLIENT_SECRET"
    }

    service = get_gmail_service(user_tokens)
    emails_data = fetch_latest_emails(service, max_results=20)

    for email in emails_data:
        db_email = Emails(
            user_id=user_id,
            gmail_message_id=email["gmail_message_id"],
            sender=email["sender"],
            subject=email["subject"],
            body=email["body"]
        )
        db.add(db_email)
    db.commit()
    return {"status": "success", "fetched": len(emails_data)}