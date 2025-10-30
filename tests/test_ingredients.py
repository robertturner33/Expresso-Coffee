import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select # ⬅️ Added import
from http import HTTPStatus
from fastapi import status # ⬅️ Added import (if using status.HTTP_201_CREATED)

# --- Application Imports ---
from app.models.ingredients import Ingredient
from app.schemas.ingredients import IngredientCreate, IngredientRead
from app.repository.ingredients import IngredientRepository
from app.service.ingredients import IngredientService

# --- REAL Data (Input) used for multiple tests ---
valid_ingredient_data = IngredientCreate(
    name="Flour",
    purchasing_cost=1.50,
    unit_amount=1000.0,
    unit_of_measure="g",
    active=True,
    allergens="Wheat"
)

# --------------------------
# --- Unit Tests: Repository Layer ---
# --------------------------

@pytest.mark.asyncio
async def test_repository_create_and_get_ingredient(db_session: AsyncSession, ingredient_repo: IngredientRepository):
    """Tests the create and get_by_name/get_by_id methods of the repository."""
    
    # FIX: AWAIT the asynchronous create method
    new_ingredient = await ingredient_repo.create(valid_ingredient_data)
    
    assert new_ingredient.id is not None
    assert new_ingredient.name == "Flour"
    
    # FIX: AWAIT the asynchronous get_by_name method
    fetched_by_name = await ingredient_repo.get_by_name("Flour")
    assert fetched_by_name.id == new_ingredient.id

# --------------------------
# --- Unit Tests: Service Layer ---
# --------------------------

@pytest.mark.asyncio
async def test_service_create_ingredient_success(db_session: AsyncSession):
    """Tests successful ingredient creation via the service layer."""
    service = IngredientService(db_session)
    
    # FIX: AWAIT the asynchronous create_ingredient method
    new_ingredient = await service.create_ingredient(valid_ingredient_data)
    
    # FIX: AWAIT the asynchronous session.execute method for direct DB check
    result = await db_session.execute(select(Ingredient).filter_by(name="Flour"))
    db_record = result.scalars().first()
    assert db_record is not None
    assert db_record.unit_of_measure == "g"

@pytest.mark.asyncio
async def test_service_create_ingredient_duplicate_failure(db_session: AsyncSession):
    """Tests failure when attempting to create a duplicate ingredient."""
    service = IngredientService(db_session)
    
    # FIX: AWAIT the asynchronous create_ingredient method
    await service.create_ingredient(valid_ingredient_data)
    
    # FIX: AWAIT the asynchronous create_ingredient call inside the context manager
    with pytest.raises(ValueError):
        await service.create_ingredient(valid_ingredient_data)

# --------------------------
# --- Integration Tests: Router/API Layer ---
# --------------------------

@pytest.mark.asyncio
async def test_integration_create_ingredient_success(client: AsyncClient, db_session: AsyncSession):
    """Tests the full API stack, which leads to REAL DB persistence."""
    
    # FIX: AWAIT the asynchronous client.post method (from httpx.AsyncClient)
    response = await client.post(
        "/ingredients/", 
        json={
            "name": "Salt",
            "active": True,
            "purchasing_cost": 0.50,
            "unit_amount": 500.0,
            "unit_of_measure": "g",
            "allergens": None
        }
    )
    
    assert response.status_code == 201 
    data = response.json()
    assert data["name"] == "Salt"
    
    # FIX: AWAIT the asynchronous session.execute method for direct DB check
    result = await db_session.execute(select(Ingredient).filter_by(name="Salt"))
    db_record = result.scalars().first()
    assert db_record is not None
    assert db_record.unit_amount == 500.0

@pytest.mark.asyncio
async def test_integration_create_ingredient_duplicate_failure(client: AsyncClient):
    """Tests the full API stack for duplicate creation failure (HTTP 400)."""
    
    # 1. FIX: AWAIT the first asynchronous client.post
    await client.post(
        "/ingredients/", 
        json={"name": "Water", "active": True, "purchasing_cost": 0.01, "unit_amount": 1.0, "unit_of_measure": "L", "allergens": None}
    )
    
    # 2. FIX: AWAIT the second asynchronous client.post
    response = await client.post(
        "/ingredients/", 
        json={"name": "Water", "active": True, "purchasing_cost": 0.02, "unit_amount": 2.0, "unit_of_measure": "L", "allergens": None}
    )
    
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]
    assert "Water" in response.json()["detail"]