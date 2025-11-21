from fastapi import HTTPException
from ..repositories.promo_codes import promo_code_repository, promo_code_by_name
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
        data = create_data.model_dump()
        # Ensure type is stored as string value, not enum object
        if hasattr(data['type'], 'value'):
            data['type'] = data['type'].value
        promo_code = await promo_code_repository.create(**data)
        return PromoCodeRead.model_validate(promo_code)

    async def get_by_name(self, name: str) -> PromoCodeRead:
        """Retrieve a promo code by its name.

        Args:
            name (str): The name of the promo code to retrieve.

        Returns:
            PromoCodeRead: The promo code as a Pydantic model.
            
        Raises:
            HTTPException: 404 if promo code not found.
        """
        promo = await promo_code_by_name.get_by_name(name)
        if promo is None:
            raise HTTPException(status_code=404, detail="Promo code not found")
        return PromoCodeRead.model_validate(promo)


promo_code_service = PromoCodeService()
promo_by_name = promo_code_service.get_by_name
