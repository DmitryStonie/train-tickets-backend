from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.errors import ApiError, ErrorCode
from app.mock.data import MOCK_TOKEN, MOCK_USER


bearer_scheme = HTTPBearer(
    auto_error=False,
    description="Введите Bearer token. Для mock-сервера используйте: mock-jwt-token",
)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict:
    """
    Mock Bearer-token validation.

    Expected header:
    Authorization: Bearer mock-jwt-token
    """
    if credentials is None:
        raise ApiError(
            code=ErrorCode.TOKEN_MISSING,
            message="JWT-токен не передан",
        )

    if credentials.scheme.lower() != "bearer":
        raise ApiError(
            code=ErrorCode.TOKEN_INVALID,
            message="JWT-токен некорректен",
        )

    if credentials.credentials != MOCK_TOKEN:
        raise ApiError(
            code=ErrorCode.TOKEN_INVALID,
            message="JWT-токен некорректен",
        )

    return MOCK_USER