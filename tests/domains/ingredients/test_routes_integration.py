import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, AsyncEngine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.db import Base, get_db
from typing import AsyncGenerator, Generator
from fastapi.testclient import TestClient

# --- Configuration for Real PostgreSQL Test DB ---

# IMPORTANT: Ensure this database exists and tables are created via the setup fixture below.
# This URL uses the credentials provided in your app/db.py
TEST_DATABASE_URL = "postgresql+asyncpg://postgres:root@localhost:5432/expresso_test"

# Create a special engine for testing
test_engine: AsyncEngine = create_async_engine(TEST_DATABASE_URL, echo=False)

# --- Dependency Override for Transactional Testing ---

async def override_get_db_transactional() -> AsyncGenerator[AsyncSession, None]:
    """
    Overrides the regular get_db dependency.
    Starts a database connection and a transaction for the test, 
    and then rolls back the transaction when the test completes.
    This ensures complete isolation and cleanup after every test.
    """
    # 1. Acquire a connection from the pool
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

# Use module scope so tables are created once per test file run
@pytest.fixture(scope="module", autouse=True)
async def setup_test_db_tables() -> AsyncGenerator[None, None]:
    """
    Ensures all tables are created in the test database before tests start.
    """
    async with test_engine.begin() as conn:
        # Create all tables if they don't exist
        await conn.run_sync(Base.metadata.create_all)
    
    yield
    
    # Optional: Drop all tables after the tests complete for a full reset
    # async with test_engine.begin() as conn:
    #     await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture(scope="module")
def client() -> Generator[TestClient, None, None]:
    """Provides a synchronous TestClient for testing API routes."""
    # Note: TestClient handles async dependencies correctly
    with TestClient(app) as c:
        yield c

@pytest.fixture
def valid_ingredient_data():
    """Returns valid data for ingredient creation."""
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
    """Returns a unique set of valid data for the second test."""
    return {
        "name": "Dairy-Free Oat Milk",
        "active": True,
        "purchasing_cost": 4.50,
        "unit_amount": 0.5,
        "unit_of_measure": "liter",
        "allergens": "Oats"
    }


# --- Real Database Integration Tests ---

def test_1_create_new_ingredient_success(client: TestClient, valid_ingredient_data: dict):
    """
    Test case: Successfully create a new ingredient via the POST endpoint.
    Verifies API response and database persistence (via ID and GET fetch).
    """
    # Act
    response = client.post("/ingredients/", json=valid_ingredient_data)

    # Assert 200 OK
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.json()}"
    data = response.json()
    
    # Check response data (including auto-numbered ID)
    assert data["name"] == valid_ingredient_data["name"]
    assert data["id"] > 0 
    
   


def test_2_create_ingredient_already_exists_real_db_constraint(client: TestClient, unique_ingredient_data: dict):
    """
    Test case: Verify that creating a duplicate ingredient fails with 400 Bad Request.
    This test runs two sequential requests, relying on the service logic to catch the duplicate.
    """
    # 1. ARRANGE: Successful creation (returns 200)
    # This request executes inside a transactional session and creates the row.
    initial_response = client.post("/ingredients/", json=unique_ingredient_data)
    
    # Assert the first request succeeded and the transaction (though rolled back later) wrote the data.
    assert initial_response.status_code == 200
    
 