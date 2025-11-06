import pytest


@pytest.mark.anyio
async def test_create_customer(async_client):
    payload = {
        "active": True,
        "first_name": "Alice",
        "last_name": "Johnson",
        "email": "alice@example.com",
        "phone_number": "1234567890",
        "lifetime_spent": 0.0,
    }
    resp = await async_client.post("/customers", json=payload)
    assert resp.status_code == 201
    data = resp.json()
    assert data["first_name"] == "Alice"
    assert data["last_name"] == "Johnson"
    assert data["email"] == "alice@example.com"
    assert data["phone_number"] == "1234567890"
    assert "id" in data
