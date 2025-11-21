from __future__ import annotations
from ..models import Product
from ..db import database_connector


class ProductRepository:

    async def create(self, **data: dict) -> Product:
        async with database_connector.get_async_session() as session:
            product = Product(**data)
            session.add(product)
            await session.commit()
            await session.refresh(product)
            return product


products_repository = ProductRepository()
