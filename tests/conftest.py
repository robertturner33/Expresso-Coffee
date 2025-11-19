from httpx import AsyncClient
import pytest
from app.models import BaseORMModel
import asyncio
from app.setup import create_app, load_env

load_env('test')

@pytest.fixture(scope="session", autouse=True)
def anyio_backend():
    return "asyncio"

@pytest.fixture(scope="session", autouse=True)
def event_loop():
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="session", autouse=True)
async def prepare_db():
    from app.db import database_connector
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.create_all)
    yield
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.drop_all)

@pytest.fixture
async def async_client():
    async with AsyncClient(app=create_app(env='test'), base_url="http://test") as client:
        yield client
