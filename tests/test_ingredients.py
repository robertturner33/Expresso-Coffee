from http import HTTPStatus
import pytest


# --- REAL Data (Input) used for multiple tests ---
valid_ingredient_data = IngredientCreate(
    name="Flour",
    purchasing_cost=1.50,
    unit_amount=1000.0,
    unit_of_measure="g",
    active=True,
    allergens="Wheat"
)

# --- Unit Tests: Repository Layer (Uses REAL DB via fixture) ---

@pytest.mark.asyncio
async def test_repository_create_and_get_ingredient(db_session: AsyncSession, ingredient_repo: IngredientRepository):
    # Data is created and persisted in the test DB
    new_ingredient = await ingredient_repo.create(valid_ingredient_data)
    
    assert new_ingredient.id is not None
    assert new_ingredient.name == "Flour"
    
    # Data is retrieved from the real DB
    fetched_by_name = await ingredient_repo.get_by_name("Flour")
    assert fetched_by_name.id == new_ingredient.id

# --- Unit Tests: Service Layer (Uses REAL DB via fixture) ---

@pytest.mark.asyncio
async def test_service_create_ingredient_success(db_session: AsyncSession):
    service = IngredientService(db_session)
    
    # REAL creation
    new_ingredient = await service.create_ingredient(valid_ingredient_data)
    
    # Verify persistence by checking the REAL database directly
    result = await db_session.execute(select(Ingredient).filter_by(name="Flour"))
    db_record = result.scalars().first()
    assert db_record is not None
    assert db_record.unit_of_measure == "g"

@pytest.mark.asyncio
async def test_service_create_ingredient_duplicate_failure(db_session: AsyncSession):
    service = IngredientService(db_session)
    
    # REAL creation
    await service.create_ingredient(valid_ingredient_data)
    
    # REAL attempt to create a duplicate, expecting a ValueError from business logic
    with pytest.raises(ValueError):
        await service.create_ingredient(valid_ingredient_data)

# --- Integration Tests: Router/API Layer (Uses REAL DB via client/dependency override) ---

@pytest.mark.asyncio
async def test_integration_create_ingredient_success(client: AsyncClient, db_session: AsyncSession):
    """Tests the full API stack, which leads to REAL DB persistence."""
    
    # REAL HTTP Request with REAL JSON data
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
    
    # Verify the creation by directly querying the REAL test database
    result = await db_session.execute(select(Ingredient).filter_by(name="Salt"))
    db_record = result.scalars().first()
    assert db_record is not None
    assert db_record.unit_amount == 500.0