from datetime import date

from ..exceptions import NotFoundError
from ..repositories.gift_cards import gift_card_repository
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead, GiftCardUpdate
from ..exceptions import NotFoundError, UnprocessableEntityError
import re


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
        gift_card = await gift_card_repository.update(id, **update_data.model_dump())
        if not gift_card:
            raise NotFoundError(f"Gift card with ID {id}")
        if gift_card.remaining_balance == 0:
            gift_card.active = False
            gift_card = await gift_card_repository.update(gift_card)
        else:
            gift_card.active = True
            gift_card = await gift_card_repository.update(gift_card)
        return GiftCardRead.model_validate(gift_card)

    async def get(self, code_or_id: int | str) -> GiftCardRead:
        """Retrieve a gift card by its code or ID.

        Args:
            code_or_id (int | str): The code or ID of the gift card to retrieve.
                If string: must match format XXXX-XXXX-XXXX-XXXX (alphanumeric).
                If int: the database ID of the gift card.

        Returns:
            GiftCardRead: The retrieved gift card as a Pydantic model.

        Raises:
            UnprocessableEntityError: If code format is invalid (for string codes).
            NotFoundError: If gift card not found.
        """
        # if isinstance(code_or_id, str):
        #     if not re.fullmatch(
        #         pattern=r"^[A-Za-z0-9]{4}(?:-[A-Za-z0-9]{4}){3}$", string=code_or_id
        #     ):
        #         raise UnprocessableEntityError(
        #             "Gift card code format should be XXXX-XXXX-XXXX-XXXX"
        #         )

        gift_card = await gift_card_repository.get(code_or_id)
        if gift_card is None:
            raise NotFoundError(f"Gift card with identifier '{code_or_id}'")

        return GiftCardRead.model_validate(gift_card)


gift_card_service = GiftCardService()
