from fastapi import Request, HTTPException, Response
import db
import secrets
import hashlib
from typing import Optional

COOKIE_NAME = "session"
COOKIE_MAX_AGE = 60 * 60 * 24 * 7  # 7 days


def get_session_user(request: Request) -> str | None:
    token = request.cookies.get(COOKIE_NAME)
    if token is None:
        return None
    return db.get_session(token)


def require_auth(request: Request) -> str:
    user = get_session_user(request)
    if user is None:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return user


def login(response: Response, username: str) -> None:
    token = db.create_session(username)
    response.set_cookie(
        key=COOKIE_NAME,
        value=token,
        max_age=COOKIE_MAX_AGE,
        httponly=True,
        samesite="lax",
    )


def logout(response: Response, request: Request) -> None:
    token = request.cookies.get(COOKIE_NAME)
    if token:
        db.delete_session(token)
    response.delete_cookie(key=COOKIE_NAME)
