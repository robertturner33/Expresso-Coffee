import pytest


@pytest.mark.anyio
async def test_create_customer(async_client):
    payload = {"name": "Alice"}
    resp = await async_client.post("/customers/", json=payload)
    assert resp.status_code == 201
    body = resp.json()
    assert body["name"] == payload["name"]
    assert "email" not in body
