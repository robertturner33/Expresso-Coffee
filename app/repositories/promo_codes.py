from ..models.promo_code import PromoCode
from ..db import database_connector
from sqlalchemy import select


class PromoCodeRepository:
    async def create(self, **create_data) -> PromoCode:
        """Create a new PromoCode record in the database.

        Args:
            **create_data: keyword arguments matching the `PromoCode`
                model fields (for example: name, description, type,
                amount, start_date, end_date, minimum_purchase_amount).

        Returns:
            PromoCode: the persisted ORM object with DB-populated fields
            available (id, created_at, updated_at, etc.).

        Raises:
            Any database/ORM exceptions raised during add/commit/refresh
            (e.g. IntegrityError). These are intentionally not swallowed
            here so that service or router layers can convert them into
            meaningful errors for API clients.
        """
        async with database_connector.get_async_session() as session:
            new_promo = PromoCode(**create_data)
            session.add(new_promo)
            await session.commit()
            await session.refresh(new_promo)
            return new_promo
    
    async def get(self, name: str | None = None, id: int | None = None) -> PromoCode | None:
        """Retrieve a PromoCode by its name or ID.

        This method searches for a promo code in the database using either
        the name or id parameter. Only one parameter should be provided at a time.
        If both are provided, name takes precedence. If neither is provided,
        the method returns None.

        Args:
            name (str | None, optional): The name of the promo code to retrieve.
                Defaults to None.
            id (int | None, optional): The ID of the promo code to retrieve.
                Defaults to None.

        Returns:
            PromoCode | None: The PromoCode object if found, otherwise None.
                Returns None if:
                - No matching record is found in the database
                - Neither name nor id is provided
        """
        async with database_connector.get_async_session() as session:
            if name is not None:
                result = await session.execute(
                    select(PromoCode).where(PromoCode.name == name)
                )
                return result.scalar_one_or_none()
            if id is not None:
                result = await session.execute(
                    select(PromoCode).where(PromoCode.id == id)
                )
                return result.scalar_one_or_none()
            return None


promo_code_repository = PromoCodeRepository()
