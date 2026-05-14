from fastapi import APIRouter, Depends, Query

from app.core.security import get_current_user
from app.mock.service import get_seats_by_trip, get_trips
from app.schemas.common import ErrorResponse
from app.schemas.seats import SeatsByTripResponse
from app.schemas.trips import TripDto


router = APIRouter(
    prefix="/trips",
    tags=["Trips"],
)


@router.get(
    "",
    summary="Получить список поездок",
    response_model=list[TripDto],
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Ошибка авторизации или некорректные параметры запроса",
        },
    },
)
def get_trip_list(
        departure: str | None = Query(
        default=None,
        description="Пункт отправления. Например: Москва",
        examples=["Москва"],
    ),
    destination: str | None = Query(
        default=None,
        description="Пункт назначения. Например: Санкт-Петербург",
        examples=["Санкт-Петербург"],
    ),
    departure_date: str | None = Query(
        default=None,
        alias="departureDate",
        description="Дата отправления в формате YYYY-MM-DD. Например: 2024-05-20",
        examples=["2024-05-20"],
    ),
    current_user: dict = Depends(get_current_user),
) -> list[TripDto]:
    """
    Returns actual trips for the main screen.

    Optional filters:
    - departure
    - destination
    - departureDate

    Aggregated fields are calculated from AVAILABLE seats:
    - availableSeatsCount
    - minPrice
    - maxPrice
    - availableCategories
    """
    return get_trips(
        departure=departure,
        destination=destination,
        departure_date=departure_date,
    )


@router.get(
    "/{trip_id}/seats",
    summary="Получить места по поездке",
    response_model=SeatsByTripResponse,
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Ошибка авторизации или поездка не найдена",
        },
    },
)
def get_trip_seats(
    trip_id: int,
    current_user: dict = Depends(get_current_user),
) -> SeatsByTripResponse:
    """
    Returns seats for the selected trip grouped by seat category.

    Used by the mobile screen “Доступные места”.
    """
    return get_seats_by_trip(trip_id=trip_id)