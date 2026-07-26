from zoneinfo import ZoneInfo

from app.auth import flow, get_authorization_url
from app.db.google_accts import GoogleAccountModel
from app.db.users import UserModel, verify_password
from app.jwt.tokenizer import Tokenizer
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from googleapiclient.discovery import build

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"status": "running"}


@app.get("/login")
def login():
    url, _ = get_authorization_url()
    return RedirectResponse(url)


@app.post("/api/auth/google")
async def api_google():
    url, _ = get_authorization_url()
    return {"url": url, "message": "Redirecting to Google..."}


@app.get("/auth/google/callback")
async def google_callback(request: Request):
    code = request.query_params.get("code")
    if not code:
        raise HTTPException(status_code=400, detail="Missing authorization code")

    flow.fetch_token(code=code)
    credentials = flow.credentials

    # Retrieve user email using Gmail API userProfile
    try:
        service = build("gmail", "v1", credentials=credentials)
        profile = service.users().getProfile(userId="me").execute()
        email = profile.get("emailAddress")
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch user profile from Google: {e}"
        )

    if not email:
        raise HTTPException(
            status_code=500, detail="Failed to retrieve email from Google profile"
        )

    # Save credentials to google_accounts table
    GoogleAccountModel.save_account(
        email=email,
        access_token=credentials.token,
        refresh_token=credentials.refresh_token,
        token_uri=credentials.token_uri,
        client_id=credentials.client_id,
        client_secret=credentials.client_secret,
        scopes=",".join(credentials.scopes) if credentials.scopes else None,
        expiry=credentials.expiry,
        user_id="test",
    )

    # Automatically create a user in local database if they don't exist yet
    user = UserModel.get_user_by_email(email)
    if not user:
        UserModel.create_user(email, "google-authenticated-user")

    token = Tokenizer.create_access_token({"email": email})

    # Redirect back to the frontend running on port 4200
    frontend_url = "http://localhost:4200"
    redirect_target = f"{frontend_url}/?token={token}&email={email}"
    return RedirectResponse(redirect_target)
