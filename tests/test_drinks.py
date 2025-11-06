from http import HTTPStatus
import pytest


@pytest.mark.anyio
async def test_create_drink_returns_201_with_expected_payload(async_client):
    # --- Seed ingredients the drink will reference ---
    seed_ings = [
        {
            "name": "Espresso Shot",
            "active": True,
            "unit_of_measure": "fl_oz",
            "unit_amount": 1.0,
            "purchasing_cost": 0.50,
        },
        {
            "name": "Caramel Syrup",
            "active": True,
            "unit_of_measure": "fl_oz",
            "unit_amount": 1.0,
            "purchasing_cost": 0.40,
        },
    ]

    created_ids = []
    for ing in seed_ings:
        r = await async_client.post("/ingredients", json=ing)
        if r.status_code != HTTPStatus.CREATED:
            pytest.fail(f"Failed to seed ingredient: {r.status_code} {r.text}")
        created_ids.append(r.json()["id"])

    ing1, ing2 = created_ids

    # --- Create the drink ---
    payload = {
        "name": "Iced Caramel Latte",
        "active": True,
        "description": "Chilled espresso with caramel",
        "ingredients": [
            {"id": ing1, "amount": 2.0, "unit": "mL"},
            {"id": ing2, "amount": 1.5, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 4.50,
        "mark_up_percentage": 60,
    }

    resp = await async_client.post("/drinks", json=payload)
    if resp.status_code != HTTPStatus.CREATED:
        pytest.fail(f"POST /drinks failed: {resp.status_code} {resp.text}")

    data = resp.json()

    # --- Basic shape ---
    for key in (
        "id",
        "name",
        "active",
        "description",
        "ingredients",
        "type",
        "production_cost",
        "mark_up_percentage",
        "sale_price",
        "created_at",
        "updated_at",
    ):
        assert key in data, f"Missing key {key} in response: {data}"

    # --- Value checks ---
    assert data["name"] == "Iced Caramel Latte"
    assert data["active"] is True
    assert data["description"] == "Chilled espresso with caramel"
    assert data["type"] == "coffee"
    assert round(float(data["production_cost"]), 2) == 4.50
    assert round(float(data["mark_up_percentage"]), 2) == 60.00
    assert round(float(data["sale_price"]), 2) == 7.20

    # ingredients echoed back with same ids/amounts/units
    assert isinstance(data["ingredients"], list) and len(data["ingredients"]) == 2
    by_id = {i["id"]: i for i in data["ingredients"]}

    assert ing1 in by_id and ing2 in by_id, f"Returned ingredient IDs: {list(by_id)}"
    assert by_id[ing1]["amount"] == 2.0 and by_id[ing1]["unit"] == "mL"
    assert by_id[ing2]["amount"] == 1.5 and by_id[ing2]["unit"] == "mL"

    # timestamps present
    assert isinstance(data["created_at"], str) and data["created_at"]
    assert isinstance(data["updated_at"], str) and data["updated_at"]

@pytest.mark.anyio
async def test_create_drink_returns_400_when_ingredient_ids_do_not_exist(async_client):
    payload = {
        "name": "Ghost Drink",
        "active": True,
        "description": "references missing ingredients",
        "ingredients": [
            {"id": 999999, "amount": 1.0, "unit": "mL"},
            {"id": 888888, "amount": 2.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 1.23,
        "mark_up_percentage": 10,
    }
    resp = await async_client.post("/drinks", json=payload)
    assert resp.status_code == HTTPStatus.BAD_REQUEST, resp.text

