from __future__ import annotations
from ..models import Product
from ..db import database_connector  


class ProductRepository:
    async def create_product(self, data: dict) -> Product:
        async with database_connector.get_session() as session:
            product = Product(**data)
            session.add(product)
            await session.commit()
            await session.refresh(product)
            print(product)
            return product

products_repository= ProductRepository()