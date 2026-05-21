from fastapi import APIRouter, Depends
from backend.gmail_client import get_gmail_service, fetch_latest_emails
from backend.database import get_db_session
from backend.models import Emails, GmailAccounts
from sqlalchemy.orm import Session
import json

router = APIRouter()

@router.post("/fetch-emails")
def fetch_emails(user_id: int, db: Session = Depends(get_db_session)):
    # Load user OAuth tokens from DB (simplified)
    user_record = db.query(GmailAccounts).filter(GmailAccounts.user_id == user_id).first()
    if not user_record:
        return {"status": "error", "message": "User OAuth tokens not found"}
    
    # Load client_id & client_secret from credentials.json
    with open("backend/credentials.json") as f:
        creds_data = json.load(f)
    client_info = creds_data.get("web") or creds_data.get("installed")
    CLIENT_ID = client_info["client_id"]
    CLIENT_SECRET = client_info["client_secret"]

    user_tokens = {
        "access_token": user_record.access_token,
        "refresh_token": user_record.refresh_token,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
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