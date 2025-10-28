import pytest
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from app.domains.gift_card.gc_db import Base, get_session
from app.main import app

from httpx import AsyncClient

DATABASE_URL = "postgresql+asyncpg://postgres:Root@localhost:5432/expresso"

engine = create_async_engine(DATABASE_URL, future=True, echo=False)
AsyncSessionTesting = sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)


async def override_get_session():
    async with AsyncSessionTesting() as session:
        yield session


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="module", autouse=True)
async def prepare_database():
    # create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # drop tables after tests
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def async_client():
    # override dependency
    app.dependency_overrides[get_session] = override_get_session
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client
    app.dependency_overrides.clear()
