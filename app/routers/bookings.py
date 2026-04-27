from fastapi import APIRouter, Depends

from app.core.security import get_current_user
from app.mock.service import cancel_booking, create_booking, get_booking, pay_booking
from app.schemas.bookings import (
    BookingDto,
    CreateBookingRequest,
    PayBookingRequest,
    PaymentResultDto,
)
from app.schemas.common import ErrorResponse


router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"],
)


@router.post(
    "",
    summary="Забронировать место",
    response_model=BookingDto,
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Ошибка авторизации, место не найдено или уже занято",
        },
    },
)
def create_booking_endpoint(
    payload: CreateBookingRequest,
    current_user: dict = Depends(get_current_user),
) -> BookingDto:
    """
    Creates a booking for the selected seat.

    Used when the user taps a seat on the “Доступные места” screen.
    Booking is created for 10 minutes.
    """
    return create_booking(seat_id=payload.seatId)


@router.get(
    "/{booking_id}",
    summary="Получить бронь по ID",
    response_model=BookingDto,
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Ошибка авторизации или бронь не найдена",
        },
    },
)
def get_booking_endpoint(
    booking_id: int,
    current_user: dict = Depends(get_current_user),
) -> BookingDto:
    """
    Returns booking details for the payment screen.
    """
    return get_booking(booking_id=booking_id)


@router.post(
    "/{booking_id}/pay",
    summary="Оплатить бронь",
    response_model=PaymentResultDto,
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Ошибка авторизации, бронь не найдена или бронь не активна",
        },
    },
)
def pay_booking_endpoint(
    booking_id: int,
    payload: PayBookingRequest,
    current_user: dict = Depends(get_current_user),
) -> PaymentResultDto:
    """
    Pays active booking.

    Used when the user taps “Оплатить” on the payment screen.
    On the mock stage payment is always successful.
    """
    result = pay_booking(
        booking_id=booking_id,
        last_name=payload.lastName,
        first_name=payload.firstName,
        middle_name=payload.middleName,
    )

    return PaymentResultDto(**result)


@router.post(
    "/{booking_id}/cancel",
    summary="Отменить бронь",
    response_model=BookingDto,
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Ошибка авторизации или бронь не найдена",
        },
    },
)
def cancel_booking_endpoint(
    booking_id: int,
    current_user: dict = Depends(get_current_user),
) -> BookingDto:
    """
    Cancels active booking.

    Used when the user leaves the payment screen and returns to available seats.
    If booking is still BOOKED, the related seat becomes AVAILABLE again.
    """
    return cancel_booking(booking_id=booking_id)