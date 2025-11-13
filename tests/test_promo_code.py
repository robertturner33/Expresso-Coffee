import pytest


@pytest.mark.anyio
async def test_create_promo(async_client):
    payload = {
        "name": "BLACKFRIDAY50",
        "description": "50 percent",
        "type": "Flat",
        "amount": 10,
        "start_date": "2025-11-02",
        "end_date": "2026-11-02",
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
