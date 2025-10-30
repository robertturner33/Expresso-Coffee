from http import HTTPStatus
import pytest


@pytest.mark.anyio
async def test_create_valid_product_returns_201_and_json(async_client):
    body = {
        "type": "Baked Good",
        "active": True,
        "name": "Blueberry Muffin",
        "vendor_id": 1,
        "purchasing_cost": 2.0,
        "mark_up_percentage": 50.0,
        "allergen_list": ["milk", "wheat"]
    }

    resp = await async_client.post("/products", json=body)
    data = resp.json()
    data.pop("id")
    sale_price = data.pop("sale_price")
    assert sale_price == body["purchasing_cost"] + (
        body["purchasing_cost"] * (body["mark_up_percentage"] / 100)
    )
    assert data == body
    assert resp.status_code == HTTPStatus.CREATED, resp.text
