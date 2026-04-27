from pydantic import BaseModel, Field


class CreateBookingRequest(BaseModel):
    seatId: int = Field(
        ...,
        description="ID выбранного места",
        examples=[505],
    )


class TicketDto(BaseModel):
    tripId: int = Field(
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
        examples=["Moscow"],
    )
    destination: str = Field(
        ...,
        description="Пункт назначения",
        examples=["Saint Petersburg"],
    )
    departureTime: str = Field(
        ...,
        description="Дата и время отправления",
        examples=["2024-05-20T10:00:00Z"],
    )
    arrivalTime: str = Field(
        ...,
        description="Дата и время прибытия",
        examples=["2024-05-20T18:00:00Z"],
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
    category: str = Field(
        ...,
        description="Категория места",
        examples=["STANDARD"],
    )
    price: float = Field(
        ...,
        description="Цена билета",
        examples=[2500.0],
    )


class BookingDto(BaseModel):
    id: int = Field(
        ...,
        description="ID брони",
        examples=[1],
    )
    seatId: int = Field(
        ...,
        description="ID забронированного места",
        examples=[505],
    )
    status: str = Field(
        ...,
        description="Статус брони: BOOKED, PAID, CANCELLED, EXPIRED, PAYMENT_FAILED",
        examples=["BOOKED"],
    )
    expiresAt: str = Field(
        ...,
        description="Дата и время истечения брони",
        examples=["2024-05-19T12:10:00Z"],
    )
    ticket: TicketDto = Field(
        ...,
        description="Информация о выбранном билете",
    )


class PayBookingRequest(BaseModel):
    lastName: str = Field(
        ...,
        description="Фамилия пассажира",
        examples=["Иванов"],
    )
    firstName: str = Field(
        ...,
        description="Имя пассажира",
        examples=["Иван"],
    )
    middleName: str | None = Field(
        default=None,
        description="Отчество пассажира. Может отсутствовать.",
        examples=["Иванович"],
    )


class PaymentResultDto(BaseModel):
    status: str = Field(
        ...,
        description="Статус оплаты: SUCCESS или FAILED",
        examples=["SUCCESS"],
    )
    bookingId: int = Field(
        ...,
        description="ID оплаченной брони",
        examples=[1],
    )
    message: str = Field(
        ...,
        description="Сообщение о результате оплаты",
        examples=["Оплата прошла успешно"],
    )