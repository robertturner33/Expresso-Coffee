import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, AsyncEngine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.db import Base, get_db
from typing import AsyncGenerator, Generator
from fastapi.testclient import TestClient


# --- Configuration for Real PostgreSQL Test DB ---

# IMPORTANT: This must point to your dedicated test database
TEST_DATABASE_URL = "postgresql+asyncpg://user:root@localhost:5432/expresso_test"

# Create a special engine for testing
test_engine: AsyncEngine = create_async_engine(TEST_DATABASE_URL, echo=False)

# --- Dependency Override for Transactional Testing ---

async def override_get_db_transactional() -> AsyncGenerator[AsyncSession, None]:
    """
    Overrides the regular get_db dependency.
    This fixture ensures transactional isolation: every API call in a test 
    runs inside a transaction which is automatically rolled back at the end of the test, 
    guaranteeing a clean state for the next test.
    """
    # 1. Acquire a connection
    async with test_engine.connect() as connection:
        # 2. Begin a transaction
        async with connection.begin() as transaction:
            # 3. Create a session bound to the connection
            TestingSessionLocal = sessionmaker(
                bind=connection,
                class_=AsyncSession,
                expire_on_commit=False,
            )
            async with TestingSessionLocal() as session:
                # 4. Yield the session to the test
                yield session
                
            # 5. Rollback the transaction (CLEANUP)
            await transaction.rollback()

# Apply the override to the FastAPI application
app.dependency_overrides[get_db] = override_get_db_transactional


# --- Fixtures and Setup ---

@pytest.fixture(scope="module", autouse=True)
async def setup_test_db_tables() -> AsyncGenerator[None, None]:
    """Ensures all tables (including 'drinks') are created once per module run."""
    async with test_engine.begin() as conn:
        # Create all models defined in Base
        await conn.run_sync(Base.metadata.create_all)
    yield


@pytest.fixture(scope="module")
def client() -> Generator[TestClient, None, None]:
    """Provides a synchronous TestClient for testing API routes."""
    with TestClient(app) as c:
        yield c

@pytest.fixture
def valid_drink_data():
    """Returns valid data for a unique drink creation."""
    return {
        "name": "Flat White",
        "active": True,
        "price": 5.25,
        "size": "small",
        "ingredients": "double espresso, textured milk"
    }

@pytest.fixture
def unique_drink_data():
    """Returns another set of unique data for testing duplicates."""
    return {
        "name": "Iced Tea",
        "active": True,
        "price": 2.50,
        "size": "large",
        "ingredients": "tea, water, lemon, sugar"
    }


# --- Real Database Integration Tests ---

def test_1_create_new_drink_success(client: TestClient, valid_drink_data: dict):
    """
    Test case: Successfully create a new drink via the POST endpoint.
    Confirms API returns 200 and the drink is persisted and readable by ID.
    """
    # Act
    response = client.post("/drinks/", json=valid_drink_data)

    # Assert 200 OK for creation
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.json()}"
    data = response.json()
    
    # Check key properties, including the auto-numbered ID
    assert data["name"] == valid_drink_data["name"]
    assert data["id"] > 0
    
    # Verify persistence by fetching the drink within the same transaction (AC: new ingredient is persisted)
    fetch_response = client.get(f"/drinks/{data['id']}")
    assert fetch_response.status_code == 200
    assert fetch_response.json()["name"] == data["name"]


def test_2_create_drink_already_exists_real_db_check(client: TestClient, unique_drink_data: dict):
    """
    Test case: Attempt to create a duplicate drink. Should fail with 400 Bad Request.
    Verifies the service layer's duplicate check works against the real DB.
    """
    # ARRANGE: Successful initial creation
    # This creates the drink in the transaction.
    initial_response = client.post("/drinks/", json=unique_drink_data)
    assert initial_response.status_code == 200
    
    # ACT: Attempt to create it again with the same unique name
    # The new POST request starts a new dependency/session, but the repository's 
    # get_by_name logic is what we are checking here (the isolation is handled per request in FastAPI TestClient).
    duplicate_response = client.post("/drinks/", json=unique_drink_data)

    # ASSERT 400 Bad Request
    assert duplicate_response.status_code == 400
    # The service raises a ValueError, which is converted to 400 by the route
    assert "already exists" in duplicate_response.json()["detail"]
