from datetime import datetime, timedelta, timezone

import os
import secrets

import jwt
from pwdlib import PasswordHash

SECRET_KEY = os.getenv("CRM_SECRET_KEY") or secrets.token_urlsafe(48)
ALGORITHM = "HS256"
ACCESS_MINUTES = 15
REFRESH_DAYS = 7

pass_hash = PasswordHash.recommended()


def hash_password(password: str):
    return pass_hash.hash(password)


def check_password(password: str, hashed: str):
    return pass_hash.verify(password, hashed)


def make_token(user_id: int, token_type: str, time_left: timedelta):
    now = datetime.now(timezone.utc)
    data = {
        "sub": str(user_id),
        "type": token_type,
        "exp": now + time_left,
    }
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)


def make_access_token(user_id: int):
    return make_token(user_id, "access", timedelta(minutes=ACCESS_MINUTES))


def make_refresh_token(user_id: int):
    return make_token(user_id, "refresh", timedelta(days=REFRESH_DAYS))


def read_token(token: str, token_type: str):
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if data.get("type") != token_type:
            return None
        return int(data["sub"])
    except Exception:
        return None
