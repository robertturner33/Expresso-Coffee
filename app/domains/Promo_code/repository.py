from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from Promo_code import models, schemas
from .models import Promo


class CustomerRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, promo: schemas.Promo) -> Promo:
        new_promo = Promo(**promo.model_dump())
        self.session.add(new_promo)
        try:
            await self.session.commit()
            await self.session.refresh(new_promo)
            return new_promo
        except IntegrityError:
            await self.session.rollback()
            raise

    async def get_by_id(self, id: int) -> Promo | None:
        result = await self.session.get(Promo, id)
        return result
