from fastapi import APIRouter, Depends

from app.core.errors import ApiError, ErrorCode
from app.core.security import get_current_user
from app.mock.data import ACCESS_TOKEN_EXPIRES_IN, MOCK_TOKEN, MOCK_USER
from app.schemas.auth import AuthResponse, LoginRequest, UserDto
from app.schemas.common import ErrorResponse


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post(
    "/login",
    summary="Авторизоваться и получить токен",
    response_model=AuthResponse,
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Ошибка авторизации",
        },
    },
)
def login(payload: LoginRequest) -> AuthResponse:
    """
    Mock login endpoint.

    Test credentials:
    - username: kassir_01
    - password: secure_password
    """
    if (
        payload.username != MOCK_USER["username"]
        or payload.password != MOCK_USER["password"]
    ):
        raise ApiError(
            code=ErrorCode.INVALID_CREDENTIALS,
            message="Неверный логин или пароль",
        )

    return AuthResponse(
        accessToken=MOCK_TOKEN,
        tokenType="bearer",
        expiresIn=ACCESS_TOKEN_EXPIRES_IN,
    )


@router.get(
    "/me",
    summary="Получить текущего пользователя по токену",
    response_model=UserDto,
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Ошибка авторизации",
        },
    },
)
def get_me(
    current_user: dict = Depends(get_current_user),
) -> UserDto:
    """
    Returns current authenticated mock user.
    """
    return UserDto(
        id=current_user["id"],
        username=current_user["username"],
    )