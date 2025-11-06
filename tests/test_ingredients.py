from http import HTTPStatus
import pytest
from datetime import datetime


@pytest.mark.anyio
async def test_create_valid_ingredient_returns_201_and_json(async_client):
    """Test creating a valid ingredient with all validation rules satisfied."""
    body = {
        "name": "Fresh_Tomato",
        "active": True,
        "purchasing_cost": 1.25,
        "unit_amount": 100.00,
        "unit_of_measure": "g",
        "allergens": None
    }

    resp = await async_client.post("/ingredients/", json=body)
    assert resp.status_code == HTTPStatus.CREATED, resp.text

    data = resp.json()
    
    assert "id" in data
    ingredient_id = data.pop("id")
    assert isinstance(ingredient_id, int)
    assert ingredient_id > 0

    assert "created_at" in data
    assert "updated_at" in data
    created_at = datetime.fromisoformat(data.pop("created_at").replace("Z", "+00:00"))
    updated_at = datetime.fromisoformat(data.pop("updated_at").replace("Z", "+00:00"))
    assert created_at == updated_at  

    assert data["name"] == body["name"]
    assert data["active"] == body["active"]
    assert float(data["purchasing_cost"]) == body["purchasing_cost"]
    assert float(data["unit_amount"]) == body["unit_amount"]
    assert data["unit_of_measure"] == body["unit_of_measure"]
    assert data["allergens"] == body["allergens"]


@pytest.mark.anyio
@pytest.mark.parametrize("invalid_data,expected_error", [
    
    ({"name": "Invalid@Name#"}, "string_does_not_match_pattern"),
    ({"name": "A" * 101}, "String_should_have_at_most_100_characters"),
    
    ({"active": None}, "Input_should_be_a_valid_boolean"),
    
    ({"purchasing_cost": 1.234}, "ensure_that_there_are_no_more_than_2_decimal_places"),
    ({"unit_amount": 1.234}, "ensure_that_there_are_no_more_than_2_decimal_places"),
    
    ({"unit_of_measure": "invalid"}, "Input_should_be_'g',_'lbs',_'c',_'oz',_'fl_oz',_'L',_'pt'_or_'qt'"),
    
    ({"allergens": "not,valid,123"}, "Allergens_must_be_words_separated_by_commas"),
])
async def test_ingredient_validation_errors(async_client, invalid_data, expected_error):
    """Test validation errors for each validation rule."""
    
    body = {
        "name": "Test Ingredient",
        "active": True,
        "purchasing_cost": 1.25,
        "unit_amount": 100.00,
        "unit_of_measure": "g",
        "allergens": None,
        **invalid_data
    }

    resp = await async_client.post("/ingredients/", json=body)
    assert resp.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, resp.text

    error_detail = resp.json()["detail"]
    assert any(expected_error in str(err.get("msg", "")) for err in error_detail)

