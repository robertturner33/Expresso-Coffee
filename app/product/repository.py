from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import exc
from app.product.model import Product
from fastapi import Depends 
from app.db import get_session

class ProductRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_product(self, product_obj: Product) -> Product:
        try:
            async with self.session.begin():
                self.session.add(product_obj)
                await self.session.flush()
                await self.session.refresh(product_obj)
            return product_obj
        except exc.SQLAlchemyError as e:
            print(f"Database Error during product creation: {e}")
            raise



def get_product_repository(session: AsyncSession = Depends(get_session)) -> ProductRepository:
    """Provides a fully initialized ProductRepository with an active DB session."""
    return ProductRepository(session=session)