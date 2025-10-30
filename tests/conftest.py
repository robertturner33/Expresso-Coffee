# conftest.py
import pytest
import asyncio
from typing import AsyncGenerator
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from app.db import Base, get_db # Import get_db for dependency override
from app.models.ingredients import Ingredient 
from app.main import app 

# Use a dedicated test database URL
TEST_DATABASE_URL = "postgresql+asyncpg://postgres:root@localhost:5432/expresso_test"

# --- Test Engine Setup (Session Scope) ---

@pytest.fixture(scope="session")
def event_loop():
    """Custom event loop fixture for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="session")
async def async_engine():
    """Creates the async test database engine and manages table creation/dropping."""
    engine = create_async_engine(TEST_DATABASE_URL, echo=False, future=True)
    
    # Create tables ONCE per test session
    async with engine.begin() as conn:
        # Assuming Base.metadata is imported from app.db
        await conn.run_sync(Base.metadata.create_all)
        
    yield engine
    
    # Drop tables ONCE after the test session
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

# --- Transactional Session Setup (Function Scope) ---

@pytest.fixture
# 🟢 CRITICAL: The session fixture must be async def and yield the session.
async def db_session(async_engine) -> AsyncGenerator[AsyncSession, None]:
    """
    Creates a new database session wrapped in a transaction for test isolation.
    All data is rolled back after the test completes.
    """
    TestingSessionLocal = async_sessionmaker(
        bind=async_engine, 
        class_=AsyncSession, 
        expire_on_commit=False, 
        autocommit=False, 
        autoflush=False
    )

    async with async_engine.begin() as conn:
        session = TestingSessionLocal(bind=conn) 
        
        def override_get_db():
            # This function provides the FastAPI dependency override
            yield session

        app.dependency_overrides[get_db] = override_get_db
        
        try:
            yield session 
            # Rollback the entire transaction to clean up data after the test
            await session.rollback() 
        finally:
            # Clean up
            await session.close()
            del app.dependency_overrides[get_db]

# --- Consuming Fixtures (MUST BE ASYNC) ---

@pytest.fixture
# 🟢 CRITICAL: This fixture MUST be async def to correctly resolve db_session
async def client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]: 
    """HTTPX client for sending requests to the FastAPI application."""
    # db_session is resolved automatically because both are async fixtures
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

@pytest.fixture
# 🟢 CRITICAL: This fixture MUST be async def to correctly resolve db_session
async def ingredient_repo(db_session: AsyncSession): 
    """Provides a real IngredientRepository instance connected to the test database."""
    # db_session is resolved automatically because both are async fixtures
    from app.repository.ingredients import IngredientRepository
    return IngredientRepository(db_session)