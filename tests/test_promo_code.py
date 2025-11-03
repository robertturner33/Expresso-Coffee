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
}
    resp = await async_client.post("/promos", json=payload)
    body = resp.json()
    promo_code_id = body.pop("id")
    assert promo_code_id is not None
    assert resp.status_code == 201
    assert body == payload