from pydantic import BaseModel, Field


class CategoryDto(BaseModel):
    code: str = Field(
        ...,
        description="Код категории места",
        examples=["STANDARD"],
    )
    name: str = Field(
        ...,
        description="Название категории места для отображения",
        examples=["Купе"],
    )