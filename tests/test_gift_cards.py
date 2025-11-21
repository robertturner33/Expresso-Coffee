import pytest


@pytest.mark.asyncio
async def test_create_gift_card(async_client):
    payload = {
        "code": "GIFT-2022-5WEB-7XYZ",
        "purchase_date": "10/30/2025",
        "initial_balance": 100.0,
        "remaining_balance": 100.0,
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
    assert (body["initial_balance"]) == payload["initial_balance"]
    assert (body["remaining_balance"]) == payload["remaining_balance"]


@pytest.mark.asyncio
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
        body["errors"][0]["msg"]
        == "Value error, Code must be in format 'DDDD-DDDD-DDDD-DDDD' with alphanumeric characters."
    )


@pytest.mark.asyncio
async def test_create_gift_card_validation_400_IBalance(async_client):
    payload = {
        "code": "GIFT-2022-5WEB-7XYZ",
        "purchase_date": "11/21/2025",
        "initial_balance": 0.0,
        "remaining_balance": 100.0,
    }
    resp = await async_client.post("/giftcards", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        body["errors"][0]["msg"]
        == "Value error, Initial balance must be greater than zero and divisible by 5."
    )


@pytest.mark.asyncio
async def test_create_gift_card_all_invalid_400_3E(async_client):
    payload = {
        "code": "GIFT-2022-5WEB-7XYZ",
        "purchase_date": "0/30/2025",
        "initial_balance": 0.00,
        "remaining_balance": -100.00,
    }
    resp = await async_client.post("/giftcards", json=payload)
    body = resp.json()
    assert resp.status_code == 400
    assert (
        body["errors"][0]["msg"]
        == "Value error, Purchase date must be in mm/dd/yyyy format (e.g., 03/15/2025)."
    )
    assert (
        body["errors"][1]["msg"]
        == "Value error, Initial balance must be greater than zero and divisible by 5."
    )
    assert (
        body["errors"][2]["msg"] == "Value error, Remaining balance cannot be negative."
    )


@pytest.mark.asyncio
async def test_update_gift_card_multiple_attributes(async_client):
    # First, create a gift card
    create_payload = {
        "code": "ABCD-1234-EFGH-5678",
        "purchase_date": "10/15/2025",
        "initial_balance": 100.0,
        "remaining_balance": 100.0,
        "active": True,
    }

    create_resp = await async_client.post("/giftcards", json=create_payload)
    assert create_resp.status_code == 201
    created_card = create_resp.json()
    gift_card_id = created_card["id"]

    # Update multiple attributes
    update_payload = {
        "code": "WXYZ-9876-MNOP-5432",
        "purchase_date": "11/20/2025",
        "initial_balance": 200.0,
        "remaining_balance": 150.0,
        "active": False,
    }

    update_resp = await async_client.patch(
        f"/giftcards/{gift_card_id}", json=update_payload
    )
    assert update_resp.status_code == 200

    updated_card = update_resp.json()
    assert updated_card["id"] == gift_card_id
    assert updated_card["code"] == update_payload["code"]
    assert updated_card["purchase_date"] == "2025-11-20"
    assert updated_card["initial_balance"] == update_payload["initial_balance"]
    assert updated_card["remaining_balance"] == update_payload["remaining_balance"]
    assert updated_card["active"] is False
