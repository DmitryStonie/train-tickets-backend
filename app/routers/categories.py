from fastapi import APIRouter, Depends

from app.core.security import get_current_user
from app.mock.service import get_categories
from app.schemas.categories import CategoryDto
from app.schemas.common import ErrorResponse


router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)


@router.get(
    "",
    summary="Получить справочник категорий мест",
    response_model=list[CategoryDto],
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Ошибка авторизации или запроса",
        },
    },
)
def get_seat_categories(
    current_user: dict = Depends(get_current_user),
) -> list[CategoryDto]:
    """
    Returns fixed seat categories:

    - ECONOMY — Плацкарт
    - STANDARD — Купе
    - BUSINESS — СВ
    - LUXURY — Люкс
    """
    return get_categories()