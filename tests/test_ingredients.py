from http import HTTPStatus
import pytest


@pytest.mark.anyio
async def test_create_valid_ingredient_returns_201_and_json(async_client):
	body = {
		"name": "Tomato",
		"active": True,
		"purchasing_cost": 1.25,
		"unit_amount": 100.0,
		"unit_of_measure": "grams",
		"allergens": None,
	}

	resp = await async_client.post("/ingredients", json=body)
	assert resp.status_code == HTTPStatus.CREATED, resp.text

	data = resp.json()
	assert "id" in data
	data.pop("id")

	assert data == body

