from __future__ import annotations
from httpx import AsyncClient
import pytest
from dotenv import load_dotenv
from app.models import BaseORMModel   

DATABASE_URL = "postgresql+asyncpg://postgres:Root@localhost:5432/expresso"

engine = create_async_engine(DATABASE_URL, future=True, echo=False)
AsyncSessionTesting = sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)


async def override_get_session():
    async with AsyncSessionTesting() as session:
        yield session

TEST_DB_SETTINGS = DBSettings()

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="session", autouse=True)
async def prepare_db():
    from app.db import database_connector
    """Drop/create all tables on the given async engine URL."""
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.create_all)
    yield
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.drop_all)

@pytest.fixture(scope="session", autouse=True)
async def async_client():
    from app.setup import create_app
    async with AsyncClient(app=create_app(), base_url="http://test") as client:
        yield client
