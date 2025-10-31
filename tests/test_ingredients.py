
import pytest


@pytest.mark.anyio
async def test_create_ingredient(async_client):
	payload = {
		"name": "Tomato",
		"active": True,
		"purchasing_cost": 1.25,
		"unit_amount": 100.0,
		"unit_of_measure": "grams",
		"allergens": None
	}
	resp = await async_client.post("/ingredients/", json=payload)
	assert resp.status_code == 201
	data = resp.json()
	assert data["name"] == payload["name"]
	assert data["active"] == payload["active"]
	assert data["purchasing_cost"] == payload["purchasing_cost"]
	assert data["unit_amount"] == payload["unit_amount"]
	assert data["unit_of_measure"] == payload["unit_of_measure"]

