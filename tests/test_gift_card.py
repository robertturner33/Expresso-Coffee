import pytest


@pytest.mark.anyio
async def test_create_giftcard(async_client):
    payload = {
  "code": "2222-1111-4444",
  "purchase_date": "2001-01-01",
  "initial_balance": 10.00,
  "remaining_balance": 5.05,
  "active": True
}
    resp = await async_client.post("/giftcards/", json=payload)
    assert resp.status_code == 201
    body = resp.json()
    assert body["code"] == payload["code"]
    assert "email" not in body