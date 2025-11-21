from fastapi import APIRouter, status, HTTPException, Body
from ..schemas.promo_code import PromoCreate, PromoCodeRead
from ..services.promo_codes import promo_code_service

promo_code_router = APIRouter(prefix="/promos", tags=["promos"])


@promo_code_router.post(
    "", response_model=PromoCodeRead, status_code=status.HTTP_201_CREATED
)
async def create_promo(promo: dict = Body()):
    """Create a new promo code using validation.
    Args:
        promo (dict): The promo code data.
    Returns:
        PromoCodeRead: The created promo code."""
    promo_card = PromoCreate.model_validate(promo)
    return await promo_code_service.create_promo(promo_card)


@promo_code_router.get('/{name}', response_model=PromoCodeRead)
async def get_promo_by_name(name: str):
    """Retrieve a promo code by its name.
    Args:
        name (str): The name of the promo code to retrieve.
    Returns:
        PromoCodeRead: The promo code.
    Raises:
        HTTPException: 404 if promo code not found."""
    return await promo_code_service.get_by_name(name)
