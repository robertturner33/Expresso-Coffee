import asyncio
import pytest
from http import HTTPStatus
from app.schemas.ingredients import IngredientCreate
from app.service.ingredients import IngredientService


@pytest.fixture(scope="module")
def event_loop():
    """Create an instance of the default event loop for each test case."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.mark.anyio
async def test_create_valid_ingredient_returns_201_and_json(prepare_db, async_client):
    """Test creating an ingredient through the API endpoint"""
    body = {
        "name": "Sugar",
        "active": True,
        "purchasing_cost": 1.5,
        "unit_amount": 100.0,
        "unit_of_measure": "grams",
        "allergens": "none"
    }
    resp = await async_client.post("/ingredients", json=body)
    data = resp.json()
    data.pop("id")
    assert data == body
    assert resp.status_code == HTTPStatus.CREATED, resp.text


@pytest.mark.anyio
async def test_ingredient_service_creates(prepare_db):
    """Test ingredient creation through service layer"""
    from app.db import database_connector
    async with database_connector.get_session() as session:
        service = IngredientService(session)
        ingredient_data = IngredientCreate(
            name="Flour",  # Changed from Salt to avoid conflict
            active=True,
            purchasing_cost=0.5,
            unit_amount=50.0,
            unit_of_measure="grams",
            allergens="none"
        )
        created = await service.create_ingredient(ingredient_data)
        assert str(created.name) == "Flour"