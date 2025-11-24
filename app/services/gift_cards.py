from ..repositories.gift_cards import gift_card_repository
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead, GiftCardUpdate


class GiftCardService:
    async def create(self, create_data: GiftCardCreate) -> GiftCardRead:
        """Create a new gift card and return its read-schema representation.

        Args:
            create_data (GiftCardCreate): Validated input payload for gift card creation.

        Returns:
            GiftCardRead: The created gift card as a Pydantic model (includes
                fields such as `id`, `created_at`, and `updated_at`).

        Raises:
            Propagates any exceptions from the repository layer (e.g.
            IntegrityError) to allow higher layers to convert them into
            HTTP responses.
        """
        gift_card = await gift_card_repository.create(**create_data.model_dump())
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

        Raises:
            Propagates any exceptions from the repository layer (e.g.
            IntegrityError, NoResultFound) to allow higher layers to convert
            them into HTTP responses.
        """
        update_dict = {
            k: v for k, v in update_data.model_dump().items() if v is not None
        }
        gift_card = await gift_card_repository.update(id, **update_dict)
        return GiftCardRead.model_validate(gift_card)


gift_card_service = GiftCardService()
