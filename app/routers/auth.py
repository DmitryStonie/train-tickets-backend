from fastapi import APIRouter, Depends

from app.core.errors import ApiError, ErrorCode
from app.core.security import ACCESS_TOKEN_EXPIRES_IN, create_access_token, get_current_user
from app.mock.data import MOCK_USER
from app.schemas.auth import AuthResponse, LoginRequest, UserDto
from app.schemas.common import ErrorResponse

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=AuthResponse, responses={400:{"model":ErrorResponse}})
def login(payload: LoginRequest) -> AuthResponse:
    if payload.username != MOCK_USER["username"] or payload.password != MOCK_USER["password"]:
        raise ApiError(code=ErrorCode.INVALID_CREDENTIALS,message="Неверный логин или пароль")
    token = create_access_token(MOCK_USER)
    return AuthResponse(accessToken=token,tokenType="bearer",expiresIn=ACCESS_TOKEN_EXPIRES_IN)

@router.get('/me', response_model=UserDto)
def get_me(current_user: dict = Depends(get_current_user)) -> UserDto:
    return UserDto(id=current_user['id'], username=current_user['username'])
