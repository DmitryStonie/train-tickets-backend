from pydantic import BaseModel, Field


class SeatDto(BaseModel):
    id: int = Field(
        ...,
        description="ID места",
        examples=[505],
    )
    carriageNumber: str = Field(
        ...,
        description="Номер вагона",
        examples=["5"],
    )
    seatNumber: str = Field(
        ...,
        description="Номер места",
        examples=["12"],
    )
    price: float = Field(
        ...,
        description="Цена места",
        examples=[2500.0],
    )
    category: str = Field(
        ...,
        description="Категория места: ECONOMY, STANDARD, BUSINESS, LUXURY",
        examples=["STANDARD"],
    )
    status: str = Field(
        ...,
        description="Статус места: AVAILABLE, BOOKED, SOLD",
        examples=["AVAILABLE"],
    )


class SeatGroupDto(BaseModel):
    category: str = Field(
        ...,
        description="Код категории места",
        examples=["STANDARD"],
    )
    categoryName: str = Field(
        ...,
        description="Название категории места для отображения",
        examples=["Купе"],
    )
    seats: list[SeatDto] = Field(
        ...,
        description="Список мест в категории",
    )


class SeatsByTripResponse(BaseModel):
    tripId: int = Field(
        ...,
        description="ID поездки",
        examples=[101],
    )
    groups: list[SeatGroupDto] = Field(
        ...,
        description="Места, сгруппированные по категориям",
    )