import os
from pathlib import Path

from app.config import SCOPES
from google_auth_oauthlib.flow import Flow

# Resolve path relative to the app directory dynamically
BASE_DIR = Path(__file__).resolve().parent.parent
CLIENT_SECRET = os.path.join(BASE_DIR, "credentials", "google_client_secret.json")

flow = Flow.from_client_secrets_file(
    CLIENT_SECRET,
    scopes=SCOPES,
    redirect_uri="http://localhost:8000/auth/google/callback",
)


def get_authorization_url():
    authorization_url, state = flow.authorization_url(
        access_type="offline", prompt="consent"
    )

    return authorization_url, state
