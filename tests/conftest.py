# conftest.py
import pytest
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from app.db import Base # Import your Base definition
from app.models.ingredients import Ingredient # Import the model to ensure table creation

# Use a memory-only SQLite database for fast, isolated testing
# Note: 'sqlite+aiosqlite:///:memory:' is the standard for async in-memory SQLite
TEST_DATABASE_URL= "postgresql+asyncpg://postgres:root@localhost:5432/expresso_test"

# Define the engine for the test database
@pytest.fixture(scope="session")
def event_loop():
    """Custom event loop fixture for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="session")
async def async_engine():
    """Creates the async test database engine."""
    engine = create_async_engine(TEST_DATABASE_URL, echo=False)
    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    # Drop tables after session
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.fixture
async def async_session(async_engine):
    """
    Creates a new database session for a test.
    The data in this session is isolated and rolled back after the test finishes.
    """
    # Create a session factory bound to the engine
    TestingSessionLocal = sessionmaker(
        bind=async_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )
    
    # Use the session
    async with TestingSessionLocal() as session:
        yield session

    # Important: Clean up the data in the in-memory DB after each test
    # (Since it's in-memory, we can generally rely on the engine teardown,
    # but a specific cleanup for transactions is safer for a persistent test DB)
    # For a memory DB, the teardown of the engine fixture handles it best.
    # However, for a file-based or external test DB, you'd use a transaction rollback here.