from http import HTTPStatus
import pytest

@pytest.mark.anyio
async def test_create_valid_drink_returns_201_and_json(async_client):
    body = {
        "name": "Espresso",
        "active": True,
        "price": 3.50,
        "size": "Medium",
        "ingredients": "Espresso beans, Water"
    }

    resp = await async_client.post("/drinks", json=body)
    data = resp.json()
    data.pop("id")
    assert data == body
    assert resp.status_code == HTTPStatus.CREATED, resp.text
