
from http import HTTPStatus
import pytest


@pytest.mark.anyio
async def test_create_valid_drink_returns_201_and_json(async_client):
    body = {
        "name": "Iced Coffee",
        "active": True,
        "description": "Cold brewed coffee with ice and milk",
        "ingredients": [
            {"id": 1, "amount": 200.0, "unit": "ml"},
            {"id": 2, "amount": 50.0, "unit": "ml"}
        ],
        "type": "coffee",
        "production_cost": 1.5,
        "mark_up_percentage": 100.0,
    }

    resp = await async_client.post("/drinks", json=body)

    
    assert resp.status_code == HTTPStatus.CREATED, resp.text

    data = resp.json()
    
    # Verify we got an ID and it's a positive integer
    assert "id" in data
    data_id = data.pop("id")
    assert isinstance(data_id, int)
    assert data_id > 0

    expected_sale = body["production_cost"] + (
        body["production_cost"] * (body["mark_up_percentage"] / 100)
    )
    assert data.pop("sale_price") == expected_sale
    assert data == body



