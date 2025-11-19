from httpx import AsyncClient
import pytest
from app.models import BaseORMModel
from dotenv import load_dotenv
import os


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="function", autouse=True)
async def prepare_db():
    # Load test environment variables before importing the DB connector
    env_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)), "environments", ".test.env"
    )
    load_dotenv(env_path)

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

    async with AsyncClient(
        app=create_app(env="test"), base_url="http://test"
    ) as client:
        yield client
