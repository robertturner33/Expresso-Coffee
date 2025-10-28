from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from .gc_schemas import GCCreate
from .gc_models import GC


class GCRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, gift_card: GCCreate) -> GC:
        new_gc = GC(**gift_card.model_dump())
        self.session.add(new_gc)
        try:
            await self.session.commit()
            await self.session.refresh(new_gc)
            return new_gc
        except IntegrityError:
            await self.session.rollback()
            raise

    async def get_by_id(self, id: int) -> GC | None:
        result = await self.session.get(GC, id)
        return result
