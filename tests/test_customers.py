import pytest


@pytest.mark.asyncio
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


@pytest.mark.asyncio
async def test_customer_validation_400(async_client):
    payload = {
        "active": True,
        "first_name": "Alice",
        "last_name": "Johnson",
        "email": "aliceexample.com",
        "phone_number": "12345678",
        "lifetime_spent": 0.0,
    }
    resp = await async_client.post("/customers", json=payload)
    data = resp.json()
    print(data)
    assert resp.status_code == 400
    assert (
        data["detail"][0]
        == "value is not a valid email address: An email address must have an @-sign."
    )

    assert data["detail"][1] == "Value error, Phone number must be 10 digits"
