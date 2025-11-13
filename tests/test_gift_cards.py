import pytest


@pytest.mark.anyio
async def test_create_gift_card(async_client):
    payload = {
        "code": "GIFT-2022-5WEB-7XYZ",
        "purchase_date": "10/30/2025",
        "initial_balance": "100.0",
        "remaining_balance": "100.0",
        "active": True,
    }

    resp = await async_client.post("/giftcards", json=payload)
    assert resp.status_code == 201
    body = resp.json()
    gift_card_id = body.pop("id")
    assert gift_card_id is not None
    assert body["code"] == payload["code"]
    assert body["purchase_date"] == "2025-10-30"
    assert body["active"] is True
    assert float(body["initial_balance"]) == payload["initial_balance"]
    assert float(body["remaining_balance"]) == payload["remaining_balance"]

@pytest.mark.anyio
async def test_create_gift_card_invalid_code_400(async_client):
    payload = {
        "code": "INVALIDCODE",
        "purchase_date": "10/30/2025",
        "initial_balance": 100.00,
        "remaining_balance": 100.00,
    }
    resp = await async_client.post("/giftcards", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        body["detail"][0]
        == "Value error, Code must be in format 'DDDD-DDDD-DDDD-DDDD' with alphanumeric characters."
    )


@pytest.mark.anyio
async def test_create_gift_card_validation_400(async_client):
    payload = {
        "code": "GIFT-2022-5WEB-7XYZ",
        "purchase_date": "10/30/2025",
        "initial_balance": 0.00,
        "remaining_balance": 100.00,
    }
    resp = await async_client.post("/giftcards", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        body["detail"][0]
        == "Value error, Initial balance must be greater than zero and divisible by 5."
    )


@pytest.mark.anyio
async def test_create_gift_card_all_invalid_400(async_client):
    payload = {
        "code": "GFT-2022-5WEB-7XYZ",
        "purchase_date": "0/30/2025",
        "initial_balance": 0.00,
        "remaining_balance": -100.00,
    }
