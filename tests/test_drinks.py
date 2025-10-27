import pytest
from app.domains.drinks.schemas import DrinkCreate

# -------------------------------
# 1. Test using DrinkService
# -------------------------------
@pytest.mark.asyncio
async def test_create_drink_service(drink_service):
    drink_data = DrinkCreate(
        name="Test Latte",
        active=True,
        price=4.5,
        size="medium",
        ingredients="Milk, Coffee"
    )
    drink = await drink_service.create_drink(drink_data)
    assert drink.id is not None
    assert drink.name == "Test Latte"

# -------------------------------
# 2. Test using FastAPI endpoint
# -------------------------------
def test_create_drink_endpoint(client):
    response = client.post("/drinks/", json={
        "name": "Test Mocha",
        "active": True,
        "price": 5.0,
        "size": "large",
        "ingredients": "Milk, Coffee, Chocolate"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Mocha"

def test_list_drinks_endpoint(client):
    response = client.get("/drinks/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
