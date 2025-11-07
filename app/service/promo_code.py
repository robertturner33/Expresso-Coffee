from ..repository.promo_code import promo_code_repository
from ..schemas.promo_code import PromoCreate, PromoCodeRead


class PromoCodeService:
    async def create_promo(self, create_data: PromoCreate) -> PromoCodeRead:
        promo_code = await promo_code_repository.create(**create_data.model_dump())
        return PromoCodeRead.model_validate(promo_code)

promo_code_service = PromoCodeService()



