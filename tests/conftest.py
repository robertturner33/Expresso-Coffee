from __future__ import annotations
from httpx import AsyncClient
import pytest
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.models import Base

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
def event_loop():
    """Custom event loop fixture for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="module")
async def prepare_db():
    """Drop/create all tables on the given async engine URL."""
    engine = create_async_engine(TEST_DB_SETTINGS.async_url+"_test", echo=False, future=True)
    async with engine.begin() as conn:
        # Assuming Base.metadata is imported from app.db
        await conn.run_sync(Base.metadata.create_all)
        yield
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
    app.dependency_overrides[database_connector.get_session] = _override_dep_gen
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

    app.dependency_overrides.clear()
