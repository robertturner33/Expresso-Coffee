import pytest


@pytest.mark.anyio
async def test_create_promo(async_client):
    payload = {
  "code": "GIFT2025ABC",
  "purchase_date": "2025-10-30",
  "initial_balance": 100.0,
  "remaining_balance": 100.0,
  "active": True
}
    resp = await async_client.post("/giftcards", json=payload)
    body = resp.json()
    assert resp.status_code == 201
    assert body["code"] == payload["code"]
    assert "email" not in body