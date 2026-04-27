from datetime import datetime, timedelta, timezone

from app.core.errors import ApiError, ErrorCode
from app.mock import data
from app.schemas.bookings import BookingDto, TicketDto
from app.schemas.categories import CategoryDto
from app.schemas.seats import SeatDto, SeatGroupDto, SeatsByTripResponse
from app.schemas.trips import TripDto


BOOKING_TTL_MINUTES = 10


def get_categories() -> list[CategoryDto]:
    """
    Return available seat categories.

    Categories are fixed on the mock stage and should be used by the mobile app
    for filters and display.
    """
    return [
        CategoryDto(
            code=category["code"],
            name=category["name"],
        )
        for category in data.CATEGORIES
    ]


def get_trips(
    departure: str | None = None,
    destination: str | None = None,
    category: str | None = None,
) -> list[TripDto]:
    """
    Return trips with optional filters.

    Filters:
    - departure: exact case-insensitive match by departure point
    - destination: exact case-insensitive match by destination point
    - category: only trips with available seats in this category
    """
    if category is not None:
        category_codes = {item["code"] for item in data.CATEGORIES}
        if category not in category_codes:
            raise ApiError(
                code=ErrorCode.INVALID_REQUEST,
                message="Некорректные параметры запроса",
            )

    result = []

    for trip in data.TRIPS:
        if departure is not None and trip["departure"].lower() != departure.lower():
            continue

        if destination is not None and trip["destination"].lower() != destination.lower():
            continue

        available_seats = [
            seat
            for seat in data.SEATS
            if seat["tripId"] == trip["id"] and seat["status"] == "AVAILABLE"
        ]

        available_categories = sorted(
            {
                seat["category"]
                for seat in available_seats
            }
        )

        if category is not None and category not in available_categories:
            continue

        prices = [
            seat["price"]
            for seat in available_seats
        ]

        min_price = min(prices) if prices else 0.0
        max_price = max(prices) if prices else 0.0

        result.append(
            TripDto(
                id=trip["id"],
                trainNumber=trip["trainNumber"],
                departure=trip["departure"],
                destination=trip["destination"],
                departureTime=trip["departureTime"],
                arrivalTime=trip["arrivalTime"],
                availableSeatsCount=len(available_seats),
                minPrice=min_price,
                maxPrice=max_price,
                availableCategories=available_categories,
            )
        )

    return result


def get_seats_by_trip(trip_id: int) -> SeatsByTripResponse:
    """
    Return seats for a trip grouped by category.

    SOLD seats are returned too at the mock stage, because it helps the mobile
    developer test visual states. If later mobile wants only AVAILABLE/BOOKED,
    this can be changed quickly.
    """
    trip_exists = any(trip["id"] == trip_id for trip in data.TRIPS)

    if not trip_exists:
        raise ApiError(
            code=ErrorCode.TRIP_NOT_FOUND,
            message="Поездка не найдена",
        )

    trip_seats = [
        seat
        for seat in data.SEATS
        if seat["tripId"] == trip_id
    ]

    category_name_by_code = {
        category["code"]: category["name"]
        for category in data.CATEGORIES
    }

    groups: list[SeatGroupDto] = []

    for category in data.CATEGORIES:
        category_code = category["code"]

        seats_in_category = [
            seat
            for seat in trip_seats
            if seat["category"] == category_code
        ]

        if not seats_in_category:
            continue

        groups.append(
            SeatGroupDto(
                category=category_code,
                categoryName=category_name_by_code[category_code],
                seats=[
                    SeatDto(
                        id=seat["id"],
                        carriageNumber=seat["carriageNumber"],
                        seatNumber=seat["seatNumber"],
                        price=seat["price"],
                        category=seat["category"],
                        status=seat["status"],
                    )
                    for seat in seats_in_category
                ],
            )
        )

    return SeatsByTripResponse(
        tripId=trip_id,
        groups=groups,
    )


def create_booking(seat_id: int) -> BookingDto:
    """
    Create booking for selected seat.

    Mock behavior:
    - AVAILABLE seat becomes BOOKED.
    - BOOKED seat returns error 4001.
    - SOLD seat returns error 4002.
    - Missing seat returns error 4003.
    """
    seat = _find_seat_by_id(seat_id)

    if seat is None:
        raise ApiError(
            code=ErrorCode.SEAT_NOT_FOUND,
            message="Место не найдено",
        )

    if seat["status"] == "BOOKED":
        raise ApiError(
            code=ErrorCode.SEAT_ALREADY_BOOKED,
            message="Место уже занято",
        )

    if seat["status"] == "SOLD":
        raise ApiError(
            code=ErrorCode.SEAT_ALREADY_SOLD,
            message="Место уже куплено",
        )

    booking_id = data.NEXT_BOOKING_ID
    data.NEXT_BOOKING_ID += 1

    expires_at = _get_expires_at()

    booking = {
        "id": booking_id,
        "seatId": seat_id,
        "status": "BOOKED",
        "expiresAt": expires_at,
        "lastName": None,
        "firstName": None,
        "middleName": None,
    }

    data.BOOKINGS.append(booking)
    seat["status"] = "BOOKED"

    return _build_booking_dto(booking)


def get_booking(booking_id: int) -> BookingDto:
    """
    Return booking by ID.
    """
    booking = _find_booking_by_id(booking_id)

    if booking is None:
        raise ApiError(
            code=ErrorCode.BOOKING_NOT_FOUND,
            message="Бронь не найдена",
        )

    return _build_booking_dto(booking)


def _find_seat_by_id(seat_id: int) -> dict | None:
    for seat in data.SEATS:
        if seat["id"] == seat_id:
            return seat

    return None


def _find_trip_by_id(trip_id: int) -> dict | None:
    for trip in data.TRIPS:
        if trip["id"] == trip_id:
            return trip

    return None


def _find_booking_by_id(booking_id: int) -> dict | None:
    for booking in data.BOOKINGS:
        if booking["id"] == booking_id:
            return booking

    return None


def _build_ticket_dto(seat: dict) -> TicketDto:
    trip = _find_trip_by_id(seat["tripId"])

    if trip is None:
        raise ApiError(
            code=ErrorCode.TRIP_NOT_FOUND,
            message="Поездка не найдена",
        )

    return TicketDto(
        tripId=trip["id"],
        trainNumber=trip["trainNumber"],
        departure=trip["departure"],
        destination=trip["destination"],
        departureTime=trip["departureTime"],
        arrivalTime=trip["arrivalTime"],
        carriageNumber=seat["carriageNumber"],
        seatNumber=seat["seatNumber"],
        category=seat["category"],
        price=seat["price"],
    )


def _build_booking_dto(booking: dict) -> BookingDto:
    seat = _find_seat_by_id(booking["seatId"])

    if seat is None:
        raise ApiError(
            code=ErrorCode.SEAT_NOT_FOUND,
            message="Место не найдено",
        )

    return BookingDto(
        id=booking["id"],
        seatId=booking["seatId"],
        status=booking["status"],
        expiresAt=booking["expiresAt"],
        ticket=_build_ticket_dto(seat),
    )


def _get_expires_at() -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=BOOKING_TTL_MINUTES)
    return expires_at.replace(microsecond=0).isoformat().replace("+00:00", "Z")

def get_booking(booking_id: int) -> BookingDto:
    """
    Return booking by ID.
    """
    booking = _find_booking_by_id(booking_id)

    if booking is None:
        raise ApiError(
            code=ErrorCode.BOOKING_NOT_FOUND,
            message="Бронь не найдена",
        )

    return _build_booking_dto(booking)

def cancel_booking(booking_id: int) -> BookingDto:
    """
    Cancel booking.

    Mock behavior:
    - BOOKED booking becomes CANCELLED.
    - The related seat becomes AVAILABLE again.
    - PAID booking does not release the seat.
    """
    booking = _find_booking_by_id(booking_id)

    if booking is None:
        raise ApiError(
            code=ErrorCode.BOOKING_NOT_FOUND,
            message="Бронь не найдена",
        )

    seat = _find_seat_by_id(booking["seatId"])

    if seat is None:
        raise ApiError(
            code=ErrorCode.SEAT_NOT_FOUND,
            message="Место не найдено",
        )

    if booking["status"] == "BOOKED":
        booking["status"] = "CANCELLED"
        seat["status"] = "AVAILABLE"

    return _build_booking_dto(booking)

def pay_booking(
    booking_id: int,
    last_name: str,
    first_name: str,
    middle_name: str | None,
):
    """
    Pay active booking.

    Mock behavior:
    - BOOKED booking becomes PAID.
    - The related seat becomes SOLD.
    - Payment is always successful on the mock stage.
    """
    booking = _find_booking_by_id(booking_id)

    if booking is None:
        raise ApiError(
            code=ErrorCode.BOOKING_NOT_FOUND,
            message="Бронь не найдена",
        )

    if booking["status"] != "BOOKED":
        raise ApiError(
            code=ErrorCode.INVALID_REQUEST,
            message="Бронь не активна",
        )

    seat = _find_seat_by_id(booking["seatId"])

    if seat is None:
        raise ApiError(
            code=ErrorCode.SEAT_NOT_FOUND,
            message="Место не найдено",
        )

    booking["lastName"] = last_name
    booking["firstName"] = first_name
    booking["middleName"] = middle_name
    booking["status"] = "PAID"

    seat["status"] = "SOLD"

    return {
        "status": "SUCCESS",
        "bookingId": booking_id,
        "message": "Оплата прошла успешно",
    }