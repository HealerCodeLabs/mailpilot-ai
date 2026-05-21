from fastapi import APIRouter
from google_auth_oauthlib.flow import Flow
from fastapi.responses import RedirectResponse
import os

router = APIRouter()

os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"  # Only for local dev

CLIENT_SECRETS_FILE = "backend/credentials.json"
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly",
          "https://www.googleapis.com/auth/gmail.compose",
          "https://www.googleapis.com/auth/gmail.send"]

@router.get("/login/google")
def google_login():
    flow = Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE,
        scopes=SCOPES,
        redirect_uri="http://localhost:3000/api/auth/google/callback"
    )
    auth_url, _ = flow.authorization_url(prompt="consent")
    return RedirectResponse(auth_url)

# Callback endpoint will exchange code for tokens