import pytest
from datetime import datetime


@pytest.mark.asyncio
async def test_create_promo(async_client):
    payload = {
        "name": "BLACKFRIDAY55",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": "02/11/2025",
        "end_date": "11/28/2025",
        "minimum_purchase_amount": 100.00,
    }

    resp = await async_client.post("/promos", json=payload)

    # debug: print server response when failing
    if resp.status_code != 201:
        try:
            print("Response body:", resp.json())
        except Exception:
            print("Response text:", await resp.aread())

    assert resp.status_code == 201

    body = resp.json()
    assert "id" in body
    body.pop("id")
    for key, value in payload.items():
        if key in ["start_date", "end_date"]:
            assert (
                datetime.strptime(body[key], "%Y-%m-%d").date()
                == datetime.strptime(value, "%m/%d/%Y").date()
            )
    else:
        assert body[key] == value


@pytest.mark.asyncio
async def test_create_promo_invalid_name(async_client):
    payload = {
        "name": "bLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": "02/11/2025",
        "end_date": "11/28/2025",
        "minimum_purchase_amount": 100.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        "Name contains invalid characters" in body["detail"][0]
        or "Name must start with a letter" in body["detail"][0]
    )


@pytest.mark.asyncio
async def test_create_promo_mpa_validation(async_client):
    payload = {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": "02/11/2025",
        "end_date": "11/28/2026",
        "minimum_purchase_amount": 0.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert "Value must be non-zero" in body["detail"][0]


@pytest.mark.asyncio
async def test_create_promo_validation(async_client):
    payload = {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": -10.0,
        "start_date": "02/11/2025",
        "end_date": "11/28/2025",
        "minimum_purchase_amount": 100.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        "Value must be at least 1.0" in body["detail"][0]
        or "Value error, Value must be non-negative." in body["detail"][0]
    )


@pytest.mark.asyncio
async def test_create_promo_code_full_validation(async_client):
    payload = {
        "name": "bLACKFRIDAY50",
        "description": "50 percent off site wide special that has a very long description exceeding the allowed length of seventy five characters!",
        "type": "invalid",
        "amount": -10.0,
        "start_date": "02/11/2025",
        "end_date": "01/01/2025",
        "minimum_purchase_amount": 0.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert len(body["detail"]) == 5


@pytest.mark.anyio
async def test_get_promo_by_name(async_client):
    payload = {
        "name": "SUMMERSALE25",
        "description": "25 percent off all items",
        "type": "percent",
        "amount": 25.0,
        "start_date": "06/01/2025",
        "end_date": "08/31/2025",
        "minimum_purchase_amount": 50.00,
    }
    create_resp = await async_client.post("/promos", json=payload)
    assert create_resp.status_code == 201
    created_promo = create_resp.json()

    # Now retrieve it by name
    get_resp = await async_client.get(f"/promos/{payload['name']}")

    assert get_resp.status_code == 200

    body = get_resp.json()
    assert body["name"] == payload["name"]
    assert body["description"] == payload["description"]
    assert body["type"] == payload["type"]
    assert body["amount"] == payload["amount"]
    assert body["id"] == created_promo["id"]


@pytest.mark.anyio
async def test_get_promo_by_name_not_found(async_client):
    resp = await async_client.get("/promos/NONEXISTENT")

    assert resp.status_code == 404
    body = resp.json()
    assert "Promo code not found" in body["detail"]
