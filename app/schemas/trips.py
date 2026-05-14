from pydantic import BaseModel, Field


class TripDto(BaseModel):
    id: int = Field(
        ...,
        description="ID поездки",
        examples=[101],
    )
    trainNumber: str = Field(
        ...,
        description="Номер поезда",
        examples=["052A"],
    )
    departure: str = Field(
        ...,
        description="Пункт отправления",
        examples=["Москва"],
    )
    destination: str = Field(
        ...,
        description="Пункт назначения",
        examples=["Санкт-Петербург"],
    )
    departureTime: str = Field(
        ...,
        description="Дата и время отправления в ISO-формате",
        examples=["2024-05-20T10:00:00Z"],
    )
    arrivalTime: str = Field(
        ...,
        description="Дата и время прибытия в ISO-формате",
        examples=["2024-05-20T18:00:00Z"],
    )
    availableSeatsCount: int = Field(
        ...,
        description="Количество доступных мест",
        examples=[3],
    )
    minPrice: float = Field(
        ...,
        description="Минимальная цена среди доступных мест",
        examples=[1500.0],
    )
    maxPrice: float = Field(
        ...,
        description="Максимальная цена среди доступных мест",
        examples=[2500.0],
    )
    availableCategories: list[str] = Field(
        ...,
        description="Список категорий, в которых есть доступные места",
        examples=[["ECONOMY", "STANDARD"]],
    )