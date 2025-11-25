from datetime import date
from ..repositories.gift_cards import gift_card_repository
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead


class GiftCardService:
    async def create(self, create_data: GiftCardCreate) -> GiftCardRead:
        # Add today's date as purchase_date
        gift_card_data = create_data.model_dump()
        gift_card_data["purchase_date"] = date.today()
        gift_card = await gift_card_repository.create(**gift_card_data)
        return GiftCardRead.model_validate(gift_card)


gift_card_service = GiftCardService()
