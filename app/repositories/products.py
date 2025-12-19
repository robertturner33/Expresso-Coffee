from __future__ import annotations
from ..models import Product
from ..db import database_connector


class ProductRepository:

    _instance: "ProductRepository | None" = None
    def __new__(cls) -> "ProductRepository":
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance
    
    @classmethod
    async def create(cls, **data: dict) -> Product:
        async with database_connector.get_async_session() as session:
            product = Product(**data)
            session.add(product)
            await session.commit()
            await session.refresh(product)
            return product
