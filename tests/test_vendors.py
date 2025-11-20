import pytest


@pytest.mark.asyncio
async def test_create_vendor(async_client):
    payload = {
        "company_name": "American Bakery",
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
                "phone_number": "1234567890",
            }
        ],
    }
    resp = await async_client.post("/vendors", json=payload)
    assert resp.status_code == 201
    body = resp.json()
    assert body["company_name"] == payload["company_name"]

    for expected, actual in zip(payload["addresses"], body["addresses"]):
        for key in expected:
            assert actual[key] == expected[key]

    for expected, actual in zip(payload["contacts"], body["contacts"]):
        for key in expected:
            assert actual[key] == expected[key]


@pytest.mark.asyncio
async def test_create_vendor_too_many_contacts(async_client):
    payload = {
        "company_name": "Bakery Inc",
        "addresses": [
            {
                "street": "456 Tech Ave",
                "city": "Silicon Valley",
                "state": "CA",
                "zip": "94043",
            }
        ],
        "contacts": [
            {
                "name": "Alice Johnson",
                "email": "alicej@mail.com",
                "title": "supervisor",
                "phone_number": "1112223333",
            },
            {
                "name": "Bob Smith",
                "email": "bobs@mail.com",
                "title": "manager",
                "phone_number": "4445556666",
            },
            {
                "name": "Charlie Brown",
                "email": "charlieb@mail.com",
                "title": "baker",
                "phone_number": "7778889999",
            },
            {
                "name": "Diana Prince",
                "email": "dianap@mail.com",
                "title": "ceo",
                "phone_number": "0001112222",
            },
        ],
    }
    resp = await async_client.post("/vendors", json=payload)
    assert resp.status_code == 400
    body = resp.json()
    assert body["detail"] == [
        "Value error, Vendor 'Bakery Inc' cannot have more than 3 contacts."
    ]


@pytest.mark.asyncio
async def test_vendor_validation(async_client):
    payload = {
        "company_name": "American Bakery",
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
                "email": "michaelscott",
                "title": "Manager",
                "phone_number": "123456",
            }
        ],
    }
    resp = await async_client.post("/vendors", json=payload)
    data = resp.json()
    print(data)
    assert resp.status_code == 400
    assert (
        data["detail"][0]
        == "value is not a valid email address: An email address must have an @-sign."
    )

    assert data["detail"][1] == "Value error, Phone number must be 10 digits"
