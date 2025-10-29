# tests/conftest.py
import asyncio
import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    AsyncEngine,
    create_async_engine,
)
from sqlalchemy.orm import sessionmaker
from typing import AsyncGenerator
from app.main import app
from app.db import Base, get_db

# -------------------------------------------------------------------
# 🔧 DATABASE CONFIGURATION
# -------------------------------------------------------------------

TEST_DATABASE_URL = "postgresql+asyncpg://postgres:root@localhost:5432/expresso_test"

# Create an async engine for the test database
test_engine: AsyncEngine = create_async_engine(TEST_DATABASE_URL, echo=False)

# Create a session factory bound to the test engine
TestingSessionLocal = sessionmaker(
    bind=test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# -------------------------------------------------------------------
# 🔁 DATABASE DEPENDENCY OVERRIDE
# -------------------------------------------------------------------

async def override_get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Overrides the app's get_db dependency for tests.
    Provides a transactional session that rolls back after each test.
    """
    async with TestingSessionLocal() as session:
        try:
            yield session
        finally:
            await session.rollback()  # ensure cleanup per test

# Apply the override to FastAPI dependency injection
app.dependency_overrides[get_db] = override_get_db

# -------------------------------------------------------------------
# 🧱 TEST DATABASE SETUP / TEARDOWN
# -------------------------------------------------------------------

@pytest.fixture(scope="session", autouse=True)
async def setup_database():
    """Create all tables at the beginning of the test session, drop after."""
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield  # Run the tests

    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

# -------------------------------------------------------------------
# 🌐 TEST CLIENT FIXTURE (ASYNC)
# -------------------------------------------------------------------

@pytest.fixture(scope="module")
async def client() -> AsyncGenerator[AsyncClient, None]:
    """
    Provides an AsyncClient to make HTTP requests to the FastAPI app.
    Works seamlessly with async dependencies and DB sessions.
    """
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

# -------------------------------------------------------------------
# 🧾 SAMPLE DATA FIXTURES
# -------------------------------------------------------------------

@pytest.fixture
def valid_ingredient_data():
    """Returns valid data for creating an ingredient."""
    return {
        "name": "Single Origin Beans",
        "active": True,
        "purchasing_cost": 25.00,
        "unit_amount": 1000.0,
        "unit_of_measure": "grams",
        "allergens": None
    }

@pytest.fixture
def unique_ingredient_data():
    """Returns unique valid data for creating another ingredient."""
    return {
        "name": "Dairy-Free Oat Milk",
        "active": True,
        "purchasing_cost": 4.50,
        "unit_amount": 0.5,
        "unit_of_measure": "liter",
        "allergens": "Oats"
    }
