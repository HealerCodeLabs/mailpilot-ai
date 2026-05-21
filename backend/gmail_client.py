from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

def get_gmail_service(user_tokens):
    creds = Credentials(
        token=user_tokens["access_token"],
        refresh_token=user_tokens["refresh_token"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=user_tokens["client_id"],
        client_secret=user_tokens["client_secret"],
        scopes=["https://www.googleapis.com/auth/gmail.readonly"]
    )
    service = build("gmail", "v1", credentials=creds)
    return service

def fetch_latest_emails(service, max_results=20):
    results = service.users().messages().list(userId="me", maxResults=max_results).execute()
    messages = results.get("messages", [])
    emails = []
    for msg in messages:
        msg_data = service.users().messages().get(userId="me", id=msg["id"], format="full").execute()
        headers = msg_data["payload"]["headers"]
        subject = next((h["value"] for h in headers if h["name"]=="Subject"), "")
        sender = next((h["value"] for h in headers if h["name"]=="From"), "")
        body = ""
        if "parts" in msg_data["payload"]:
            for part in msg_data["payload"]["parts"]:
                if part["mimeType"] == "text/plain":
                    body = part["body"].get("data", "")
                    break
        else:
            body = msg_data["payload"]["body"].get("data", "")
        emails.append({
            "gmail_message_id": msg["id"],
            "sender": sender,
            "subject": subject,
            "body": body,
            "date": msg_data.get("internalDate")
        })
    return emails

from googleapiclient.errors import HttpError
from email.mime.text import MIMEText
import base64

def create_gmail_draft(service, to_email: str, subject: str, body: str):
    """Create a Gmail draft without sending"""
    message = MIMEText(body)
    message['to'] = to_email
    message['subject'] = subject
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode()

    try:
        draft = service.users().drafts().create(
            userId="me",
            body={"message": {"raw": raw_message}}
        ).execute()
        return draft
    except HttpError as error:
        print(f"An error occurred: {error}")
        return None