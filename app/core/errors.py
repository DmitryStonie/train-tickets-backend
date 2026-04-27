from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.schemas.common import ErrorResponse


class ApiError(Exception):
    """
    Controlled API error.

    All expected business/API errors should be raised through this class.
    The mobile client receives the unified error format:
    {
        "code": int,
        "message": string
    }
    """

    def __init__(self, code: int, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(message)


class ErrorCode:
    """
    Internal numeric error codes.

    Ranges:
    1000-1999 — auth
    2000-2999 — validation / bad request
    3000-3999 — trips
    4000-4999 — seats
    5000-5999 — bookings / payments
    9000-9999 — server errors
    """

    # Auth
    INVALID_CREDENTIALS = 1001
    TOKEN_MISSING = 1002
    TOKEN_EXPIRED = 1003
    TOKEN_INVALID = 1004

    # Validation
    INVALID_REQUEST = 2001

    # Trips
    TRIP_NOT_FOUND = 3001

    # Seats
    SEAT_ALREADY_BOOKED = 4001
    SEAT_ALREADY_SOLD = 4002
    SEAT_NOT_FOUND = 4003

    # Bookings / payments
    BOOKING_NOT_FOUND = 5001
    BOOKING_EXPIRED = 5002
    PAYMENT_FAILED = 5003

    # Server
    INTERNAL_SERVER_ERROR = 9001


async def api_error_handler(request: Request, exc: ApiError) -> JSONResponse:
    """
    Convert controlled ApiError exceptions to unified JSON response.
    """
    error = ErrorResponse(
        code=exc.code,
        message=exc.message,
    )

    return JSONResponse(
        status_code=400,
        content=error.model_dump(),
    )


async def validation_error_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """
    Convert FastAPI/Pydantic validation errors to the same mobile-friendly format.

    Example:
    {
        "code": 2001,
        "message": "Некорректные параметры запроса"
    }
    """
    error = ErrorResponse(
        code=ErrorCode.INVALID_REQUEST,
        message="Некорректные параметры запроса",
    )

    return JSONResponse(
        status_code=400,
        content=error.model_dump(),
    )