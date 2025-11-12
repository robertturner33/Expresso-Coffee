import pytest


@pytest.mark.anyio
async def test_create_promo(async_client):
    payload = {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": "2025-11-20T00:00:00",
        "end_date": "2025-11-28T23:59:59",
        "minimum_purchase_amount": 100.00,
    }

    resp = await async_client.post("/promos", json=payload)

    assert resp.status_code == 201

    body = resp.json()
    assert "id" in body
    body.pop("id")
    for k in ["start_date", "end_date"]:
        assert k in body
    for key, value in payload.items():
        assert body[key] == value


@pytest.mark.anyio
async def test_create_promo_invalid_name(async_client):
    payload = {
        "name": "bLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": "2025-11-20T00:00:00",
        "end_date": "2025-11-28T23:59:59",
        "minimum_purchase_amount": 100.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        body["detail"][0]
        == "Value error, Promo Code should include only capital letters and numbers."
    )


@pytest.mark.anyio
async def test_create_promo_mpa_validation(async_client):
    payload = {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": "2025-11-20T00:00:00",
        "end_date": "2025-11-28T23:59:59",
        "minimum_purchase_amount": 0.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert body["detail"][0] == "Value error, Minimum purchase amount must be entered and be above $0." 


@pytest.mark.anyio
async def test_create_promo_validation(async_client):
    payload = {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 0.05,
        "start_date": "2025-11-20T00:00:00",
        "end_date": "2025-11-28T23:59:59",
        "minimum_purchase_amount": 100.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        body["detail"][0]
        == "Value error, Amount must be a whole number when type is 'percent'."
    )