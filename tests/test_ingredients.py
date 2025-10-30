import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

# Import application components
from app.main import app as fast_app
from app.db import get_db
from app.models.ingredients import Ingredient
from app.service.ingredients import IngredientService
from app.schemas.ingredients import IngredientCreate
from app.repository.ingredients import IngredientRepository


# --- Test Fixture for API Integration ---

@pytest.fixture(scope="module")
def client_with_db_override(async_session: AsyncSession):
    """
    Provides a FastAPI TestClient where the production 'get_db' dependency 
    is replaced with one that yields the test 'async_session' from conftest.py.
    """
    # Define a new dependency function that uses the fixture's session
    async def override_get_db():
        yield async_session

    # Apply the override to the main application
    fast_app.dependency_overrides[get_db] = override_get_db
    
    # Use the TestClient context manager
    with TestClient(fast_app) as client:
        yield client
        
    # Clean up the override after the module tests are complete
    del fast_app.dependency_overrides[get_db]


# --- Service Layer Tests (No Mocking) ---

@pytest.mark.asyncio
async def test_service_create_ingredient_success(async_session: AsyncSession):
    """
    Tests IngredientService's successful creation and persistence using a real DB session.
    Verifies business logic (creation) and repository interaction (persistence).
    """
    # Arrange
    service = IngredientService(db=async_session)
    
    ingredient_data = IngredientCreate(
        name="Pepper",
        purchasing_cost=0.05,
        unit_amount=100.0,
        unit_of_measure="g",
        active=True,
    )
    
    # Act
    created_ingredient = await service.create_ingredient(ingredient_data)

    # Assert persistence
    assert created_ingredient.id is not None
    assert created_ingredient.name == "Pepper"
    
    # Assert retrieval from the database (using repo directly for verification)
    repo = IngredientRepository(async_session)
    fetched_ingredient = await repo.get_by_id(created_ingredient.id)
    assert fetched_ingredient.name == "Pepper"


@pytest.mark.asyncio
async def test_service_create_ingredient_already_exists(async_session: AsyncSession):
    """
    Tests IngredientService's business rule: creating a duplicate ingredient 
    name raises a ValueError.
    """
    # Arrange
    service = IngredientService(db=async_session)
    
    # 1. Create the ingredient once (persists to the session provided by conftest)
    first_data = IngredientCreate(
        name="Salt",
        purchasing_cost=0.02,
        unit_amount=1000.0,
        unit_of_measure="g",
        active=True
    )
    await service.create_ingredient(first_data) 
    
    # 2. Attempt to create the ingredient again
    second_data = IngredientCreate(
        name="Salt", # Same name
        purchasing_cost=0.03,
        unit_amount=500.0,
        unit_of_measure="g",
        active=True
    )
    
    # Act & Assert
    with pytest.raises(ValueError, match="Ingredient 'Salt' already exists."):
        await service.create_ingredient(second_data)
        
    # Ensure only one ingredient named "Salt" exists in the database
    db_result = await async_session.execute(
        select(Ingredient).filter(Ingredient.name == "Salt")
    )
    all_salts = db_result.scalars().all()
    assert len(all_salts) == 1


# --- API Integration Tests (Full Stack) ---

@pytest.mark.asyncio
async def test_api_create_ingredient_success(
    client_with_db_override: TestClient, 
    async_session: AsyncSession
):
    """
    Tests the POST /ingredients endpoint for successful ingredient creation,
    verifying both the API response and database persistence.
    """
    
    new_ingredient_data = {
        "name": "Pork",
        "active": True,
        "purchasing_cost": 5.99,
        "unit_amount": 1.0,
        "unit_of_measure": "Kg",
        "allergens": None
    }

    # ACT 1: Make the POST request to the API endpoint
    response = client_with_db_override.post("/ingredients/", json=new_ingredient_data)

    # ASSERT 1: API Response Check (Status Code and Payload)
    assert response.status_code == 200
    created_data = response.json()
    assert created_data["name"] == "Pork"
    assert created_data["unit_of_measure"] == "Kg"
    assert "id" in created_data 
    
    ingredient_id = created_data["id"]

    # ASSERT 2: Database Persistence Check
    # Execute a SELECT query directly on the test session to confirm data persisted
    db_result = await async_session.execute(
        select(Ingredient).filter(Ingredient.id == ingredient_id)
    )
    persisted_ingredient = db_result.scalars().first()
    
    assert persisted_ingredient is not None
    assert persisted_ingredient.name == "Pork"


@pytest.mark.asyncio
async def test_api_create_ingredient_duplicate_failure(client_with_db_override: TestClient):
    """
    Tests the POST /ingredients endpoint for the duplicate name error path,
    verifying the 400 status code and error message returned by the service layer.
    """
    
    duplicate_ingredient_data = {
        "name": "Tomato",
        "active": True,
        "purchasing_cost": 1.50,
        "unit_amount": 1000.0,
        "unit_of_measure": "g",
        "allergens": None
    }
    
    # ACT 1: First successful creation (persists "Tomato" to the test DB)
    response_1 = client_with_db_override.post("/ingredients/", json=duplicate_ingredient_data)
    assert response_1.status_code == 200
    
    # ACT 2: Attempt duplicate creation (triggers service validation)
    response_2 = client_with_db_override.post("/ingredients/", json=duplicate_ingredient_data)

    # ASSERT: API Response Check for 400 Bad Request
    assert response_2.status_code == 400
    error_detail = response_2.json()
    # Verifies the exact error message raised by the IngredientService
    assert error_detail["detail"] == "Ingredient 'Tomato' already exists."
