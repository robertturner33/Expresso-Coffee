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
                "street": "456 First Ave",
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
    assert "errors" in body
    msgs = [e.get("msg") for e in body["errors"]]
    assert any("Value must not exceed item count of 3" in m for m in msgs)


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
    assert resp.status_code == 400
    assert "errors" in data
    msgs = [e.get("msg") for e in data["errors"]]
    assert any("Invalid email address" in (m or "") for m in msgs)
    assert any("Invalid phone number format" in (m or "") for m in msgs)


@pytest.mark.asyncio
async def test_update_vendor(async_client):
    create_payload = {
        "company_name": "Original Vendor",
        "addresses": [
            {
                "street": "100 First St",
                "city": "Metropolis",
                "state": "NY",
                "zip": "10001",
            }
        ],
        "contacts": [
            {
                "name": "Clark Kent",
                "email": "clark@mail.com",
                "title": "supervisor",
                "phone_number": "2125551234",
            }
        ],
    }
    create_resp = await async_client.post("/vendors", json=create_payload)
    assert create_resp.status_code == 201
    vendor_id = create_resp.json()["id"]

    update_payload = {
        "company_name": "Updated Vendor",
        "addresses": [
            {
                "street": "200 Second St",
                "city": "Gotham",
                "state": "NJ",
                "zip": "07001",
            }
        ],
        "contacts": [
            {
                "name": "Bruce Wayne",
                "email": "bruce@mail.com",
                "title": "CEO",
                "phone_number": "9735554321",
            }
        ],
    }
    update_resp = await async_client.patch(f"/vendors/{vendor_id}", json=update_payload)
    assert update_resp.status_code == 200
    updated = update_resp.json()
    assert updated["company_name"] == update_payload["company_name"]
    assert updated["addresses"][0]["street"] == update_payload["addresses"][0]["street"]
    assert updated["contacts"][0]["name"] == update_payload["contacts"][0]["name"]


@pytest.mark.asyncio
async def test_update_vendor_name(async_client):
    create_payload = {
        "company_name": "Vendor Name Test",
        "addresses": [
            {
                "street": "300 Third St",
                "city": "Star City",
                "state": "CA",
                "zip": "90001",
            }
        ],
        "contacts": [
            {
                "name": "Oliver Queen",
                "email": "oliver@mail.com",
                "title": "Owner",
                "phone_number": "3105556789",
            }
        ],
    }
    create_resp = await async_client.post("/vendors", json=create_payload)
    assert create_resp.status_code == 201
    vendor_id = create_resp.json()["id"]

    patch_payload = {"company_name": "Renamed Vendor"}
    patch_resp = await async_client.patch(
        f"/vendors/{vendor_id}/name", json=patch_payload
    )
    assert patch_resp.status_code == 200
    patched = patch_resp.json()
    assert patched["company_name"] == patch_payload["company_name"]
    assert patched["addresses"][0]["street"] == create_payload["addresses"][0]["street"]
    assert patched["contacts"][0]["name"] == create_payload["contacts"][0]["name"]


@pytest.mark.asyncio
async def test_get_vendor_by_name(async_client):
    create_payload = {
        "company_name": "Some Bread Company",
        "addresses": [
            {
                "street": "500 Tech Ave",
                "city": "San Francisco",
                "state": "CA",
                "zip": "94105",
            }
        ],
        "contacts": [
            {
                "name": "Jane Smith",
                "email": "jane@mail.com",
                "email": "jane@tech.com",
                "title": "Director",
                "phone_number": "4155551234",
            }
        ],
    }
    create_resp = await async_client.post("/vendors", json=create_payload)
    assert create_resp.status_code == 201

    get_resp = await async_client.get(f"/vendors/{create_payload['company_name']}")
    assert get_resp.status_code == 200
    vendor = get_resp.json()
    assert vendor["company_name"] == create_payload["company_name"]
    assert vendor["addresses"][0]["street"] == create_payload["addresses"][0]["street"]
    assert vendor["contacts"][0]["name"] == create_payload["contacts"][0]["name"]


@pytest.mark.asyncio
async def test_get_vendor_by_name_not_found(async_client):
    get_resp = await async_client.get("/vendors/NonexistentVendor")
    assert get_resp.status_code == 404
    body = get_resp.json()
    assert "detail" in body
