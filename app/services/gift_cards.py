from datetime import date
from ..repositories.gift_cards import gift_card_repository
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead, GiftCardUpdate
from ..exceptions import NotFoundError
from fastapi import HTTPException


class GiftCardService:
    async def create(self, create_data: GiftCardCreate) -> GiftCardRead:
        """Create a new gift card and return its read-schema representation.

        Args:
            create_data (GiftCardCreate): Validated input payload for gift card creation.

        Returns:
            GiftCardRead: The created gift card as a Pydantic model (includes
                fields such as `id`, `created_at`, and `updated_at`).
        """
        gift_card_data = create_data.model_dump()
        gift_card_data["purchase_date"] = date.today()
        gift_card = await gift_card_repository.create(**gift_card_data)
        return GiftCardRead.model_validate(gift_card)

    async def update(self, id: int, update_data: GiftCardUpdate) -> GiftCardRead:
        """Update an existing gift card and return its read-schema representation.

        Args:
            id (int): The ID of the gift card to update.
            update_data (GiftCardUpdate): Validated input payload for gift card update.
                Only fields with non-None values will be updated.

        Returns:
            GiftCardRead: The updated gift card as a Pydantic model (includes
                fields such as `id`, `created_at`, and `updated_at`).
        """
        gift_card = await gift_card_repository.update(
            id, **update_data.model_dump(exclude_none=True)
        )
        if not gift_card:
            raise NotFoundError(f"Gift card with ID {id}")
        if gift_card.remaining_balance <= 0:
            gift_card.active = False
            gift_card = await gift_card_repository.update(gift_card)
        return GiftCardRead.model_validate(gift_card)
    
    async def read(self, code: str | None = None, id: int | None = None) -> GiftCardRead:
        """Retrieve a gift card by its code or ID.

        Args:
            code (str | None): The code of the gift card to retrieve.
            id (int | None): The ID of the gift card to retrieve. 
        Returns:
            GiftCardRead: The retrieved gift card as a Pydantic model.
            
        Raises:
            HTTPException: 404 if gift card not found.
        """
        gift_card = await gift_card_repository.read(code=code, id=id)
        if gift_card is None:
            raise HTTPException(status_code=404, detail="Gift card not found")
        return GiftCardRead.model_validate(gift_card)

    async def read_identifier(self, identifier: str) -> GiftCardRead:
        """Retrieve a gift card by identifier (ID or code).

        If the identifier is numeric, it's treated as an ID.
        Otherwise, it's treated as a code.

        Args:
            identifier (str): The ID (numeric) or code of the gift card.
            
        Returns:
            GiftCardRead: The retrieved gift card as a Pydantic model.
            
        Raises:
            HTTPException: 404 if gift card not found.
        """
        try:
            id_value = int(identifier)
            return await self.read(id=id_value)
        except ValueError:
            return await self.read(code=identifier)


gift_card_service = GiftCardService()
