import pytest
from datetime import datetime

@pytest.mark.anyio
async def test_create_promo(async_client):
    payload = {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 50.0,
        "start_date": "02/11/2025",
        "end_date": "11/28/2025",
        "minimum_purchase_amount": 100.00,
    }

    resp = await async_client.post("/promos", json=payload)

    assert resp.status_code == 201

    body = resp.json()
    assert "id" in body
    body.pop("id")
    for key, value in payload.items():
        if key in ["start_date", "end_date"]:
         assert datetime.strptime(body[key], "%Y-%m-%d").date() == datetime.strptime(value, "%m/%d/%Y").date()
    else:
        assert body[key] == value


@pytest.mark.anyio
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
        "start_date": "02/11/2025",
        "end_date": "11/28/2026",
        "minimum_purchase_amount": 0.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        body["detail"][0]
        == "Value error, Minimum purchase amount must be entered and be above $0."
    )


@pytest.mark.anyio
async def test_create_promo_validation(async_client):
    payload = {
        "name": "BLACKFRIDAY50",
        "description": "50 percent off site wide special",
        "type": "percent",
        "amount": 0.05,
        "start_date": "02/11/2025",
        "end_date": "11/28/2025",
        "minimum_purchase_amount": 100.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        body["detail"][0]
        == "Value error, Amount must be a whole number when type is 'percent'."
    )


@pytest.mark.anyio
async def test_create_promo_code_full_validation(async_client):
    payload = {
        "name": "bLACKFRIDAY50",
        "description": "50 percent off site wide special that has a very long description exceeding the allowed length of seventy five characters!",
        "type": "half-off",
        "amount": -10.0,
        "start_date": "02/11/2025",
        "end_date": "01/01/2025",
        "minimum_purchase_amount": 0.00,
    }
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        body["detail"][0]
        == "Value error, Promo Code should include only capital letters and numbers."
    )
    assert (
        body["detail"][1]
        == "Value error, Description can not be longer than 75 characters."
    )
    assert (
        body["detail"][2]
        == "Value error, Type must be either 'flat' or 'percent'."
    )
    assert body["detail"][3] == "Value error, End date must occur after start date."
    assert body["detail"][4] == "Value error, Minimum purchase amount must be entered and be above $0."
    # assert body["detail"][5] == "Value error, Minimum purchase amount must be entered and be above $0."
    # assert (
        # body["detail"][6]
        # == "Value error, Minimum purchase amount must be entered and be above $0."
    
