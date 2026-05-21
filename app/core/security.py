from datetime import datetime, timedelta, timezone
import base64
import hashlib
import hmac
import json

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.errors import ApiError, ErrorCode
from app.mock.data import MOCK_USER

SECRET_KEY = "super-secret-dev-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRES_IN = 3600

bearer_scheme = HTTPBearer(auto_error=False)


def _b64encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _b64decode(data: str) -> bytes:
    padding = '=' * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding)


def create_access_token(user: dict) -> str:
    header = {"alg": ALGORITHM, "typ": "JWT"}
    payload = {
        "sub": str(user["id"]),
        "username": user["username"],
        "exp": int((datetime.now(timezone.utc) + timedelta(seconds=ACCESS_TOKEN_EXPIRES_IN)).timestamp())
    }
    header_b64 = _b64encode(json.dumps(header,separators=(",",":")).encode())
    payload_b64 = _b64encode(json.dumps(payload,separators=(",",":")).encode())
    signing_input = f"{header_b64}.{payload_b64}".encode()
    signature = hmac.new(SECRET_KEY.encode(), signing_input, hashlib.sha256).digest()
    return f"{header_b64}.{payload_b64}.{_b64encode(signature)}"


def verify_token(token: str) -> dict:
    try:
        header_b64, payload_b64, signature_b64 = token.split('.')
        signing_input = f"{header_b64}.{payload_b64}".encode()
        expected = _b64encode(hmac.new(SECRET_KEY.encode(), signing_input, hashlib.sha256).digest())
        if not hmac.compare_digest(expected, signature_b64):
            raise ValueError()
        payload = json.loads(_b64decode(payload_b64))
        if payload['exp'] < int(datetime.now(timezone.utc).timestamp()):
            raise ValueError()
        return payload
    except Exception:
        raise ApiError(code=ErrorCode.TOKEN_INVALID,message="JWT-токен некорректен")


def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme)) -> dict:
    if credentials is None:
        raise ApiError(code=ErrorCode.TOKEN_MISSING,message="JWT-токен не передан")
    payload = verify_token(credentials.credentials)
    return {"id": int(payload['sub']), "username": payload['username']}
