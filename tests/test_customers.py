import pytest


@pytest.mark.anyio
async def test_create_promo(async_client):
    payload = {
  "name": "Bob Ross",
  "description": "summer sale",
  "type": "Flat",
  "amount": 10,
  "start_date": "2001-01-01",
  "end_date": "2002-02-01",
  "id": 1
}
    resp = await async_client.post("/customers/", json=payload)
    assert resp.status_code == 201
    body = resp.json()
    assert body["name"] == payload["name"]
    assert "email" not in body
