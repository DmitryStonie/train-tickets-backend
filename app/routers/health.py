from fastapi import APIRouter


router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get(
    "",
    summary="Проверить, что сервер запущен",
    response_model=dict[str, str],
)
def health_check() -> dict[str, str]:
    """
    Simple health check endpoint.

    Used by developers to verify that the backend server is running.
    """
    return {
        "status": "ok",
    }