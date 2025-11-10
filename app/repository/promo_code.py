from ..models.promo_code import PromoCode
from ..db import database_connector


class PromoCodeRepository:
    async def create(self, **create_data) -> PromoCode:
        async with database_connector.get_session() as session:
            new_promo = PromoCode(**create_data)
            session.add(new_promo)
            await session.commit()
            await session.refresh(new_promo)
            return new_promo


promo_code_repository = PromoCodeRepository() 
