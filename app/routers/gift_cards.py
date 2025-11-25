from fastapi import APIRouter, status, Body, HTTPException
from pydantic import ValidationError
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead
from ..services.gift_cards import gift_card_service


gift_card_router = APIRouter(prefix="/giftcards", tags=["giftcards"])


@gift_card_router.post(
    "", response_model=GiftCardRead, status_code=status.HTTP_201_CREATED
)
async def create_gift_card(payload: dict = Body()):
    """Create a new gift card using validation.

    Args:
        payload (dict): The gift card data.
    Returns:
        Gift_Card_Read: The created gift card.
    """
    try:
        gift_card_data = GiftCardCreate.model_validate(payload)
        return await gift_card_service.create(gift_card_data)
    except ValidationError as e:
        messages = [err["msg"] for err in e.errors()]
        raise HTTPException(status_code=400, detail=messages or ["Invalid input"])
