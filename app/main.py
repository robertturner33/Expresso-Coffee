from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db import database, Base
from .domains.customers.routes import router as customer_router
from app.product.router import router as product_router
from app.purchase.router import router as purchase_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with database.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(title="FastAPI Starter", lifespan=lifespan)
app.include_router(customer_router)
app.include_router(product_router)
app.include_router(purchase_router)
