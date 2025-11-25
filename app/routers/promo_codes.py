from fastapi import APIRouter, status, Query
from ..schemas.promo_code import PromoCreate, PromoCodeRead
from ..services.promo_codes import promo_code_service

promo_code_router = APIRouter(prefix="/promos", tags=["promos"])


@promo_code_router.post(
    "", response_model=PromoCodeRead, status_code=status.HTTP_201_CREATED
)
async def create(promo: PromoCreate):
    """Create a new promo code.

    Args:
        promo (PromoCreate): The promo code data.

    Returns:
        PromoCodeRead: The created promo code.
    """
    return await promo_code_service.create_promo(promo)


@promo_code_router.get("/{identifier}", response_model=PromoCodeRead)
async def read(identifier: str):
    """Retrieve a promo code by ID or name.

    Args:
        identifier (str): The ID (numeric) or name of the promo code to retrieve.

    Returns:
        PromoCodeRead: The promo code.
    """
    return await promo_code_service.get_promo_by_identifier(identifier)
