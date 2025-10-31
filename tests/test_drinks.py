from http import HTTPStatus
import pytest

@pytest.mark.anyio
async def test_create_valid_drink_returns_201_and_json(async_client):
    body = {
        "name": "Espresso",
        "active": True,
        "description": "Classic Italian espresso",
        "type": "coffee",
        "production_cost": 1.50,
        "markup_percentage": 150.0,
        "ingredients": [
            {
                "ingredient_id": 1,  # Assuming we have an espresso beans ingredient with ID 1
                "amount": 18,
                "unit": "g"
            },
            {
                "ingredient_id": 2,  # Assuming we have water as ingredient with ID 2
                "amount": 40,
                "unit": "ml"
            }
        ]
    }

    resp = await async_client.post("/drinks", json=body)
    data = resp.json()
    
    # Verify the response status code
    assert resp.status_code == HTTPStatus.CREATED, resp.text
    
    # Verify all the fields in the response
    assert data["name"] == body["name"]
    assert data["active"] == body["active"]
    assert data["description"] == body["description"]
    assert data["type"] == body["type"]
    assert data["production_cost"] == body["production_cost"]
    assert data["markup_percentage"] == body["markup_percentage"]
    
    # Verify calculated sale price
    expected_sale_price = body["production_cost"] + (body["production_cost"] * (body["markup_percentage"] / 100))
    assert data["sale_price"] == expected_sale_price
    
    # Verify ingredients
    assert len(data["ingredients"]) == len(body["ingredients"])
    for i, ingredient in enumerate(data["ingredients"]):
        assert ingredient["ingredient_id"] == body["ingredients"][i]["ingredient_id"]
        assert ingredient["amount"] == body["ingredients"][i]["amount"]
        assert ingredient["unit"] == body["ingredients"][i]["unit"]

    # Verify ID was returned
    assert "id" in data
