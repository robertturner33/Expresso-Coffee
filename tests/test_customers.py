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
    resp = await async_client.post("/customers", json=payload)
    assert resp.status_code == 201
    data = resp.json()
    assert data[payload] == payload
    # assert data["firstname"] == "Alice"
    # assert data["lastname"] == "Johnson"
    # assert data["email"] == "alice@example.com"
    # assert data["lifetime_spent"] == 0.00
