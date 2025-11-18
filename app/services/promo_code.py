from ..repositories.promo_codes import promo_code_repository
from ..schemas.promo_code import PromoCreate, PromoCodeRead


class PromoCodeService:
    async def create_promo(self, create_data: PromoCreate) -> PromoCodeRead:
        """Create a new promo code and return its read-schema representation.

        Args:
            create_data (PromoCreate): validated input payload for promo
                creation.

        Returns:
            PromoCodeRead: the created promo as a Pydantic model (includes
            fields such as `id`, `created_at`, and `updated_at`).

        Raises:
            Propagates any exceptions from the repository layer (e.g.
            IntegrityError) to allow higher layers to convert them into
            HTTP responses.
        """
        promo_code = await promo_code_repository.create(**create_data.model_dump())
        return PromoCodeRead.model_validate(promo_code)

promo_code_service = PromoCodeService()



