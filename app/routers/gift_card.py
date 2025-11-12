from fastapi import APIRouter, status
from ..schemas.gift_card import Gift_Card_Create, Gift_Card_Read
from ..service.gift_card import gift_card_service

gift_card_router = APIRouter(prefix="/giftcards", tags=["giftcards"])


@gift_card_router.post(
    "", response_model=Gift_Card_Read, status_code=status.HTTP_201_CREATED
)
async def create_promo(
    gift_card: Gift_Card_Create,
):
    """
    Create a new gift card.
    """
    return await gift_card_service.create(gift_card)

