from fastapi import APIRouter, status, Body, HTTPException
from pydantic import ValidationError
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead
from fastapi import APIRouter, status
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead, GiftCardUpdate
from ..services.gift_cards import gift_card_service


gift_card_router = APIRouter(prefix="/giftcards", tags=["giftcards"])


@gift_card_router.post(
    "", response_model=GiftCardRead, status_code=status.HTTP_201_CREATED
)
async def create(gift_card: GiftCardCreate):
    """Create a new gift card.

    Args:
        gift_card (GiftCardCreate): The gift card data.

    Returns:
        GiftCardRead: The created gift card.
    """
    return await gift_card_service.create(gift_card)


@gift_card_router.get("/{identifier}", response_model=GiftCardRead)
async def read(identifier: str):
    """Retrieve a gift card by ID or code.

    Args:
        identifier (str): The ID (numeric) or code of the gift card to retrieve.

    Returns:
        GiftCardRead: The gift card.
    """
    return await gift_card_service.read_identifier(identifier)


@gift_card_router.patch(
    "/{id}", response_model=GiftCardRead, status_code=status.HTTP_200_OK
)
async def update(id: int, gift_card: GiftCardUpdate):
    """Partially update an existing gift card.

    Args:
        id (int): The ID of the gift card to update.
        gift_card (GiftCardUpdate): The gift card data to update.
            Only include fields you want to change.

    Returns:
        GiftCardRead: The updated gift card.
    """
    return await gift_card_service.update(id, gift_card)


