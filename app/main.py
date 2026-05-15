from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from app.core.errors import ApiError, api_error_handler, validation_error_handler
from app.routers import auth, bookings, categories, health, trips


app = FastAPI(
    title="Train Tickets Backend API",
    description="Mock backend API for train ticket booking mobile app",
    version="0.1.0",
)


app.add_exception_handler(ApiError, api_error_handler)
app.add_exception_handler(RequestValidationError, validation_error_handler)


app.include_router(
    health.router,
    prefix="/api",
)

app.include_router(
    auth.router,
    prefix="/api",
)

app.include_router(
    categories.router,
    prefix="/api",
)

app.include_router(
    trips.router,
    prefix="/api",
)

app.include_router(
    bookings.router,
    prefix="/api",
)


@app.get("/", tags=["Root"])
def root() -> dict[str, str]:
    """
    Root endpoint for quick manual check.
    Main API documentation is available at /docs.
    """
    return {
        "message": "Train Tickets Backend API is running",
        "docs": "/docs",
        "health": "/api/health",
    }