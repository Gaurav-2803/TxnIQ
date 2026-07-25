from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from zoneinfo import ZoneInfo

from app.auth import get_authorization_url, flow

app = FastAPI()


@app.get("/")
def home():
    return {"status": "running"}


@app.get("/login")
def login():

    url, _ = get_authorization_url()

    return RedirectResponse(url)


@app.get("/auth/google/callback")
async def google_callback(request: Request):
    code = request.query_params.get("code")

    flow.fetch_token(code=code)

    credentials = flow.credentials

    return {
        "access_token": credentials.token,
        "refresh_token": credentials.refresh_token,
        "expiry": str(credentials.expiry.astimezone(ZoneInfo("Asia/Kolkata"))),
    }
