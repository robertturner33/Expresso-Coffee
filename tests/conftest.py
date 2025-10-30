from __future__ import annotations
from httpx import AsyncClient
import pytest
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

load_dotenv()

from app.db import DBSettings, DatabaseConnector
from app.models import Base
from app.main import app 

TEST_DB_SETTINGS = DBSettings()

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="module")
async def prepare_db(async_url: str):
    """Drop/create all tables on the given async engine URL."""
    engine = create_async_engine(async_url+"_test", echo=False, future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        yield
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()



@pytest.fixture(scope="session")
async def async_client():
    """
    Per-test TestClient.
    We create a brand-new engine/sessionmaker bound to THIS test's loop
    and override get_session to yield sessions from it.
    """
    async def _override_dep_gen():
        engine = create_async_engine(TEST_DB_SETTINGS.async_url+"_test", echo=False, future=True)
        session_factory = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)
        try:
            async with session_factory() as session:
                yield session
        finally:
            await engine.dispose()

    from app.main import app
    app.dependency_overrides[DatabaseConnector.get_session] = _override_dep_gen
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

    app.dependency_overrides.clear()
