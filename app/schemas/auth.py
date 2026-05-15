from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    username: str = Field(
        ...,
        description="Логин пользователя",
        examples=["kassir_01"],
    )
    password: str = Field(
        ...,
        description="Пароль пользователя",
        examples=["secure_password"],
    )


class AuthResponse(BaseModel):
    accessToken: str = Field(
        ...,
        description="JWT-токен доступа. На mock-этапе возвращается фиксированный токен.",
        examples=["mock-jwt-token"],
    )
    tokenType: str = Field(
        ...,
        description="Тип токена",
        examples=["bearer"],
    )
    expiresIn: int = Field(
        ...,
        description="Время жизни токена в секундах",
        examples=[3600],
    )


class UserDto(BaseModel):
    id: int = Field(
        ...,
        description="ID пользователя",
        examples=[1],
    )
    username: str = Field(
        ...,
        description="Логин пользователя",
        examples=["kassir_01"],
    )