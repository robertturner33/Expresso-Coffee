from sqlalchemy.ext.asyncio import AsyncSession
from app.product.repository import ProductRepository
from app.product.schema import ProductCreate
from app.product.model import Product


class ProductService:
    def __init__(self, session: AsyncSession):
        self.repo = ProductRepository(session)

    async def create(self, payload: ProductCreate) -> Product:
        return await self.repo.create_product(payload.model_dump())
