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
    assert body["detail"] == "Value error, Promo Code should include only capital letters and numbers."