from http import HTTPStatus
import pytest

@pytest.mark.anyio
async def test_create_valid_ingredient_returns_201_and_json(async_client):
    body = {
        "name": "Espresso Beans",
        "active": True,
        "purchasing_cost": 15.0,
        "unit_amount": 1.0,
        "unit_of_measure": "kg",
        "allergens": "Coffee"
    }

    resp = await async_client.post("/ingredients", json=body)
    data = resp.json()
    data.pop("id") 
    assert data == body # the variable "data" is not defined.
    assert resp.status_code == HTTPStatus.CREATED, resp.text
