from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_session
from sqlalchemy.orm import sessionmaker, declarative_base
import os

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+asyncpg://postgres:Root@localhost:5432/expresso"
)

engine = create_async_engine(DATABASE_URL, future=True)
AsyncSessionLocal = async_session(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)

Base = declarative_base() 


async def get_session():
    async with AsyncSessionLocal() as session:
        yield session
