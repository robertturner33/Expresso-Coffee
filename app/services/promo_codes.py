from ..repositories.promo_codes import promo_code_repository
from ..schemas.promo_code import PromoCreate, PromoCodeRead
from ..exceptions import NotFoundError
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
    
    async def get(self, id_or_name: str | int) -> PromoCodeRead:
        """Retrieve a promo code by its name or ID.

        Args:
            id_or_name: The ID or name of the promo code to retrieve. 
        Returns:
            PromoCodeRead: The retrieved promo code as a Pydantic model.
        """    
        promo_code = await promo_code_repository.get(id_or_name)
        if promo_code is None:
            raise NotFoundError(f"Promo code with {'id' if isinstance(id_or_name, int) else 'name'} '{id_or_name}'")
        return PromoCodeRead.model_validate(promo_code)

promo_code_service = PromoCodeService()



