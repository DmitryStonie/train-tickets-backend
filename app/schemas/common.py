from pydantic import BaseModel, Field


class ErrorResponse(BaseModel):
    code: int = Field(
        ...,
        description="Внутренний код ошибки для мобильного приложения",
        examples=[4001],
    )
    message: str = Field(
        ...,
        description="Сообщение об ошибке для отображения пользователю",
        examples=["Место уже занято"],
    )