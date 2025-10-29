import pytest


@pytest.mark.anyio
async def test_create_vendor(async_client):
    payload = {
        "companyname": "American Bakery",
        "address": [
            {
                "street": "123 Main St",
                "city": "Springfield",
                "state": "IL",
                "zip": "62701",
            }
        ],
        "contact": [
            {
                "name": "Michael Scott",
                "email": "michaelscott@dundermifflin.com",
                "title": "Manager",
                "phone": "555-1234",
            }
        ],
    }
    resp = await async_client.post("/vendors/", json=payload)
    print("Response JSON:", resp.json())
    assert resp.status_code == 201
    body = resp.json()
    assert body["companyname"] == "American Bakery"
    assert body["zip"] == "62701"
