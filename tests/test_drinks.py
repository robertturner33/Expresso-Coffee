from http import HTTPStatus
import pytest


@pytest.mark.asyncio
async def test_create_drink_returns_201_with_expected_payload(async_client):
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

    assert data["name"] == "Iced Caramel Latte"
    assert data["active"] is True
    assert data["description"] == "Chilled espresso with caramel"
    assert data["type"] == "coffee"
    assert round(float(data["production_cost"]), 2) == 4.50
    assert round(float(data["mark_up_percentage"]), 2) == 60.00
    assert round(float(data["sale_price"]), 2) == 7.20

    assert isinstance(data["ingredients"], list) and len(data["ingredients"]) == 2
    by_id = {i["id"]: i for i in data["ingredients"]}

    assert ing1 in by_id and ing2 in by_id, f"Returned ingredient IDs: {list(by_id)}"
    assert by_id[ing1]["amount"] == 2.0 and by_id[ing1]["unit"] == "mL"
    assert by_id[ing2]["amount"] == 1.5 and by_id[ing2]["unit"] == "mL"

    assert isinstance(data["created_at"], str) and data["created_at"]
    assert isinstance(data["updated_at"], str) and data["updated_at"]


@pytest.mark.asyncio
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


@pytest.mark.asyncio
async def test_create_drink_returns_422_when_active_missing(async_client):
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED, r.text
    ing_id = r.json()["id"]

    payload = {
        "name": "Latte No Active",
        "description": "Missing active field",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=payload)
    assert resp.status_code == HTTPStatus.BAD_REQUEST, resp.text


@pytest.mark.asyncio
async def test_create_drink_returns_422_when_active_not_boolean(async_client):
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED, r.text
    ing_id = r.json()["id"]

    payload = {
        "name": "Latte Bad Active",
        "active": [],
        "description": "active must be boolean",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=payload)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text


@pytest.mark.asyncio
async def test_create_drink_returns_422_when_name_missing(async_client):
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED, r.text
    ing_id = r.json()["id"]

    payload = {
        "active": True,
        "description": "Missing name field",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=payload)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text


@pytest.mark.asyncio
async def test_create_drink_returns_422_when_name_too_long(async_client):
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED, r.text
    ing_id = r.json()["id"]

    payload = {
        "name": "X" * 101,
        "active": True,
        "description": "Name is longer than 100 characters",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=payload)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text


@pytest.mark.asyncio
async def test_create_drink_returns_422_when_unit_invalid(async_client):
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED, r.text
    ing_id = r.json()["id"]

    payload = {
        "name": "Bad Unit Drink",
        "active": True,
        "description": "Unit must be tsp, tbsp, or mL",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "oz"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=payload)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text


@pytest.mark.asyncio
async def test_create_drink_returns_422_when_type_not_allowed(async_client):
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED, r.text
    ing_id = r.json()["id"]

    payload = {
        "name": "Invalid Type Drink",
        "active": True,
        "description": "Type not in allowed list",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "juice",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=payload)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text


@pytest.mark.asyncio
async def test_create_drink_rounds_production_cost_to_two_decimals(async_client):
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED, r.text
    ing_id = r.json()["id"]

    payload = {
        "name": "Bad Precision Cost",
        "active": True,
        "description": "Production cost must have two decimal precision",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 1.239,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=payload)
    assert resp.status_code == HTTPStatus.CREATED, resp.text

    body = resp.json()
    assert float(body["production_cost"]) == 1.24
    expected_sale = 1.24 * (1 + 50 / 100)
    assert float(body["sale_price"]) == pytest.approx(expected_sale, rel=1e-2)


@pytest.mark.asyncio
async def test_create_drink_returns_422_when_mark_up_percentage_not_whole_number(
    async_client,
):
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED, r.text
    ing_id = r.json()["id"]

    payload = {
        "name": "Bad Markup",
        "active": True,
        "description": "Markup must be whole number",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 12.5,
    }
    resp = await async_client.post("/drinks", json=payload)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text


@pytest.mark.asyncio
async def test_update_drink_ingredients_returns_200_with_updated_ingredients(async_client):
    """Test successful update of drink ingredients."""
    # Create ingredients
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
        {
            "name": "Vanilla Syrup",
            "active": True,
            "unit_of_measure": "fl_oz",
            "unit_amount": 1.0,
            "purchasing_cost": 0.45,
        },
    ]

    created_ids = []
    for ing in seed_ings:
        r = await async_client.post("/ingredients", json=ing)
        if r.status_code != HTTPStatus.CREATED:
            pytest.fail(f"Failed to seed ingredient: {r.status_code} {r.text}")
        created_ids.append(r.json()["id"])

    ing1, ing2, ing3 = created_ids

    # Create a drink with initial ingredients
    drink_payload = {
        "name": "Test Latte",
        "active": True,
        "description": "A test latte",
        "ingredients": [
            {"id": ing1, "amount": 2.0, "unit": "mL"},
            {"id": ing2, "amount": 1.5, "unit": "mL"},
        ],
        "type": "latte",
        "production_cost": 4.50,
        "mark_up_percentage": 60,
    }

    resp = await async_client.post("/drinks", json=drink_payload)
    if resp.status_code != HTTPStatus.CREATED:
        pytest.fail(f"Failed to create drink: {resp.status_code} {resp.text}")
    
    drink_id = resp.json()["id"]

    # Update the ingredients list
    update_payload = {
        "ingredients": [
            {"id": ing2, "amount": 2.5, "unit": "tbsp"},
            {"id": ing3, "amount": 1.0, "unit": "tsp"},
        ]
    }

    resp = await async_client.patch(f"/drinks/{drink_id}/ingredients", json=update_payload)
    assert resp.status_code == HTTPStatus.OK, resp.text

    data = resp.json()
    
    # Verify response structure
    assert "id" in data
    assert "name" in data
    assert "ingredients" in data
    assert data["id"] == drink_id
    assert data["name"] == "Test Latte"
    
    # Verify ingredients were updated
    assert isinstance(data["ingredients"], list)
    assert len(data["ingredients"]) == 2
    
    by_id = {i["id"]: i for i in data["ingredients"]}
    assert ing2 in by_id and ing3 in by_id
    assert by_id[ing2]["amount"] == 2.5 and by_id[ing2]["unit"] == "tbsp"
    assert by_id[ing3]["amount"] == 1.0 and by_id[ing3]["unit"] == "tsp"
    
    # Verify ing1 is no longer in the list
    assert ing1 not in by_id


@pytest.mark.asyncio
async def test_update_drink_ingredients_returns_404_when_drink_not_found(async_client):
    """Test that updating ingredients for non-existent drink returns 404."""
    # Create an ingredient
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED
    ing_id = r.json()["id"]

    update_payload = {
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ]
    }

    resp = await async_client.patch("/drinks/999999/ingredients", json=update_payload)
    assert resp.status_code == HTTPStatus.NOT_FOUND, resp.text


@pytest.mark.asyncio
async def test_update_drink_ingredients_returns_400_when_ingredient_ids_invalid(async_client):
    """Test that updating with invalid ingredient IDs returns 400."""
    # Create an ingredient and a drink
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED
    ing_id = r.json()["id"]

    drink_payload = {
        "name": "Test Drink",
        "active": True,
        "description": "A test drink",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=drink_payload)
    assert resp.status_code == HTTPStatus.CREATED
    drink_id = resp.json()["id"]

    # Try to update with non-existent ingredient IDs
    update_payload = {
        "ingredients": [
            {"id": 999999, "amount": 1.0, "unit": "mL"},
            {"id": 888888, "amount": 2.0, "unit": "mL"},
        ]
    }

    resp = await async_client.patch(f"/drinks/{drink_id}/ingredients", json=update_payload)
    assert resp.status_code == HTTPStatus.BAD_REQUEST, resp.text


@pytest.mark.asyncio
async def test_update_drink_ingredients_returns_422_when_unit_invalid(async_client):
    """Test that updating with invalid unit returns 422."""
    # Create an ingredient and a drink
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED
    ing_id = r.json()["id"]

    drink_payload = {
        "name": "Test Drink Unit",
        "active": True,
        "description": "A test drink",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=drink_payload)
    assert resp.status_code == HTTPStatus.CREATED
    drink_id = resp.json()["id"]

    # Try to update with invalid unit
    update_payload = {
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "oz"},  # Invalid unit
        ]
    }

    resp = await async_client.patch(f"/drinks/{drink_id}/ingredients", json=update_payload)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text


@pytest.mark.asyncio
async def test_update_drink_ingredients_returns_422_when_amount_zero_or_negative(async_client):
    """Test that updating with zero or negative amount returns 422."""
    # Create an ingredient and a drink
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED
    ing_id = r.json()["id"]

    drink_payload = {
        "name": "Test Drink Amount",
        "active": True,
        "description": "A test drink",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=drink_payload)
    assert resp.status_code == HTTPStatus.CREATED
    drink_id = resp.json()["id"]

    # Try to update with zero amount
    update_payload = {
        "ingredients": [
            {"id": ing_id, "amount": 0, "unit": "mL"},
        ]
    }

    resp = await async_client.patch(f"/drinks/{drink_id}/ingredients", json=update_payload)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text

    # Try to update with negative amount
    update_payload = {
        "ingredients": [
            {"id": ing_id, "amount": -1.5, "unit": "mL"},
        ]
    }

    resp = await async_client.patch(f"/drinks/{drink_id}/ingredients", json=update_payload)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text


@pytest.mark.asyncio
async def test_update_drink_ingredients_can_clear_all_ingredients(async_client):
    """Test that updating with empty ingredients list clears all ingredients."""
    # Create an ingredient and a drink
    seed_ing = {
        "name": "Test Ingredient",
        "active": True,
        "unit_of_measure": "fl_oz",
        "unit_amount": 1.0,
        "purchasing_cost": 0.50,
    }
    r = await async_client.post("/ingredients", json=seed_ing)
    assert r.status_code == HTTPStatus.CREATED
    ing_id = r.json()["id"]

    drink_payload = {
        "name": "Test Drink Clear",
        "active": True,
        "description": "A test drink",
        "ingredients": [
            {"id": ing_id, "amount": 1.0, "unit": "mL"},
        ],
        "type": "coffee",
        "production_cost": 3.50,
        "mark_up_percentage": 50,
    }

    resp = await async_client.post("/drinks", json=drink_payload)
    assert resp.status_code == HTTPStatus.CREATED
    drink_id = resp.json()["id"]

    # Update with empty ingredients list
    update_payload = {
        "ingredients": []
    }

    resp = await async_client.patch(f"/drinks/{drink_id}/ingredients", json=update_payload)
    assert resp.status_code == HTTPStatus.OK, resp.text
    
    data = resp.json()
    assert len(data["ingredients"]) == 0
