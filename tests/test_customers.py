import pytest


@pytest.mark.anyio
async def test_create_customer(async_client):
    payload = {
        "active": True,
        "firstname": "Alice",
        "lastname": "Johnson",
        "email": "alice@example.com",
        "lifetime_spent": 0.0,
    }
    resp = await async_client.post("/customers/", json=payload)
    assert resp.status_code == 201
    data = resp.json()
    assert data["firstname"] == payload["firstname"]
    assert data["lastname"] == payload["lastname"]
    assert data["email"] == "alice@example.com"
