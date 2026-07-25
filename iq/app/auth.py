from pathlib import Path

from google_auth_oauthlib.flow import Flow

from app.config import SCOPES

CLIENT_SECRET = "credentials/client_secret.json"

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
