import pytest


@pytest.mark.asyncio
async def test_create_purchase_returns_201(async_client):
    """
    Simple POST test for /purchases endpoint — no validation checks.
    """

    body = {
        "customer_id": 1,
        "promo_code_id": None,
        "purchase_total": 25.50,
        "products": [
            {"product_id": 1, "quantity": 2},
            {"product_id": 2, "quantity": 1},
        ],
        "payment_method": "cash",
    }

    response = await async_client.post("/purchases", json=body)
    data = response.json()
    assert response.status_code == 201, response.text
    assert "id" in data
    assert data["customer_id"] == 1
    assert isinstance(data["products"], list)
