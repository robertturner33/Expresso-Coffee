from fastapi import HTTPException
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
    
    async def get_promo(self, name: str | None = None, id: int | None = None) -> PromoCodeRead:
        """Retrieve a promo code by its name or ID.

        Args:
            name (str | None): The name of the promo code to retrieve.
            id (int | None): The ID of the promo code to retrieve. 
        Returns:
            PromoCodeRead: The retrieved promo code as a Pydantic model.
            
        Raises:
            HTTPException: 404 if promo code not found.
        """
        promo_code = await promo_code_repository.get(name=name, id=id)
        if promo_code is None:
            raise HTTPException(status_code=404, detail="Promo code not found")
        return PromoCodeRead.model_validate(promo_code)

    async def get_promo_by_identifier(self, identifier: str) -> PromoCodeRead:
        """Retrieve a promo code by identifier (ID or name).

        If the identifier is numeric, it's treated as an ID.
        Otherwise, it's treated as a name.

        Args:
            identifier (str): The ID (numeric) or name of the promo code.
            
        Returns:
            PromoCodeRead: The retrieved promo code as a Pydantic model.
            
        Raises:
            HTTPException: 404 if promo code not found.
        """
        try:
            id_value = int(identifier)
            return await self.get_promo(id=id_value)
        except ValueError:
            return await self.get_promo(name=identifier)

promo_code_service = PromoCodeService()



