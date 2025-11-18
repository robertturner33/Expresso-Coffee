from httpx import AsyncClient
import pytest
from app.models import BaseORMModel
from app.setup import load_env

pytest_plugins = ("pytest_asyncio",)


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="session", autouse=True)
async def prepare_db():
    load_env("test")
    from app.db import database_connector

    """Drop/create all tables on the given async engine URL."""
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.create_all)
    yield
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.drop_all)


@pytest.fixture(scope="function")
async def async_client():
    from app.setup import create_app

    async with AsyncClient(app=create_app(env='test'), base_url="http://test") as client:
        yield client
