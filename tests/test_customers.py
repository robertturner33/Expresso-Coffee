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


@pytest.mark.anyio
async def test_customer_validation_422(async_client):
    payload = {
        "active": True,
        "first_name": "Alice",
        "last_name": "Johnson",
        "email": "aliceexample.com",
        "phone_number": "12345678",
        "lifetime_spent": 0.0,
    }
    resp = await async_client.post("/customers", json=payload)
    assert resp.status_code == 422
    data = resp.json()
    assert data["detail"][0]["loc"] == ["body", "email"]
    assert data["detail"][1]["loc"] == ["body", "phone_number"]
    assert (
        data["detail"][0]["msg"]
        == "value is not a valid email address: An email address must have an @-sign."
    )
    assert data["detail"][1]["msg"] == "String should match pattern '^\d{10}$'"
