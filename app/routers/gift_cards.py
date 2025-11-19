from fastapi import APIRouter, status, Body, HTTPException
from pydantic import ValidationError
from ..schemas.gift_cards import Gift_Card_Create, Gift_Card_Read
from ..services.gift_cards import gift_card_service
from ..repositories.gift_cards import update_gift_card


gift_card_router = APIRouter(prefix="/giftcards", tags=["giftcards"])


@gift_card_router.post(
    "", response_model=Gift_Card_Read, status_code=status.HTTP_201_CREATED
)
async def create_gift_card(payload: dict = Body()):
    """Create a new gift card using validation.

    Args:
        payload (dict): The gift card data.
    Returns:
        Gift_Card_Read: The created gift card.
    """
    try:
        gift_card_data = Gift_Card_Create.model_validate(payload)
        return await gift_card_service.create(gift_card_data)
    except ValidationError as e:
        messages = [err["msg"] for err in e.errors()]
        raise HTTPException(status_code=400, detail=messages or ["Invalid input"])


@gift_card_router.patch(
    "/{id}", response_model=Gift_Card_Read, status_code=status.HTTP_200_OK
)
async def update_gift_card(id: int, payload: dict = Body()):
    """Update an existing gift card using validation.

    Args:
        id (int): The ID of the gift card to update.
        payload (dict): The gift card data to update.
    Returns:
        Gift_Card_Read: The updated gift card.
    """
    try:
        gift_card_data = Gift_Card_Create.model_validate(payload)
        return await gift_card_service.update_gift_card(id, gift_card_data)
    except ValidationError as e:
        messages = [err["msg"] for err in e.errors()]
        raise HTTPException(status_code=400, detail=messages or ["Invalid input"])
