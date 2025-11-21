from sqlalchemy import select
from ..models.promo_code import PromoCode
from ..db import database_connector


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


promo_code_repository = PromoCodeRepository()


class Promo_Code_by_name:
    async def get_by_name(self, name: str) -> PromoCode | None:
        """Retrieve a PromoCode record by its name.

        Args:
            name (str): The name of the promo code to retrieve.

        Returns:
            PromoCode | None: The PromoCode object if found, otherwise None.
        """
        async with database_connector.get_async_session() as session:
            result = await session.execute(
                select(PromoCode).where(PromoCode.name == name)
            )
            promo_code = result.scalar_one_or_none()
            return promo_code


promo_code_by_name = Promo_Code_by_name()
