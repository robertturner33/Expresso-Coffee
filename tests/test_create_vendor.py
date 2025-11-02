import pytest
from http import HTTPStatus


@pytest.mark.anyio
async def test_create_vendor(async_client):
    payload = {
        "companyname": "American Bakery",
        "addresses": [
            {
                "street": "123 Main St",
                "city": "Springfield",
                "state": "IL",
                "zip": "62701",
            }
        ],
        "contacts": [
            {
                "name": "Michael Scott",
                "email": "michaelscott@dundermifflin.com",
                "title": "Manager",
                "phone": "555-1234",
            }
        ],
    }
    resp = await async_client.post("/vendors/", json=payload)
    assert resp.status_code == 201
    body = resp.json()
    assert body["companyname"] == payload["companyname"]

    for expected, actual in zip(payload["addresses"], body["addresses"]):
        for key in expected:
            assert actual[key] == expected[key]

    for expected, actual in zip(payload["contacts"], body["contacts"]):
        for key in expected:
            assert actual[key] == expected[key]
