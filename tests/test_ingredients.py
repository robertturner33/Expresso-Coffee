from http import HTTPStatus
import pytest
from datetime import datetime


@pytest.mark.anyio
async def test_create_valid_ingredient_returns_201_and_json(async_client):
    """Test creating a valid ingredient with all validation rules satisfied."""
    body = {
        "name": "Fresh Tomato",
        "active": True,
        "purchasing_cost": 1.25,
        "unit_amount": 100.00,
        "unit_of_measure": "g",
        "allergens": None
    }

    resp = await async_client.post("/ingredients/", json=body)
    assert resp.status_code == HTTPStatus.CREATED, resp.text

    data = resp.json()
    
    # Verify ID is present and valid
    assert "id" in data
    ingredient_id = data.pop("id")
    assert isinstance(ingredient_id, int)
    assert ingredient_id > 0

    # Verify timestamps are present and valid
    assert "created_at" in data
    assert "updated_at" in data
    created_at = datetime.fromisoformat(data.pop("created_at").replace("Z", "+00:00"))
    updated_at = datetime.fromisoformat(data.pop("updated_at").replace("Z", "+00:00"))
    assert created_at == updated_at  # Should be equal for new creation

    # Compare remaining fields
    assert data["name"] == body["name"]
    assert data["active"] == body["active"]
    assert float(data["purchasing_cost"]) == body["purchasing_cost"]
    assert float(data["unit_amount"]) == body["unit_amount"]
    assert data["unit_of_measure"] == body["unit_of_measure"]
    assert data["allergens"] == body["allergens"]


@pytest.mark.anyio
@pytest.mark.parametrize("invalid_data,expected_error", [
    # Name validation
    ({"name": "Invalid@Name#"}, "string does not match pattern"),
    ({"name": "A" * 101}, "String should have at most 100 characters"),
    # Required field validation
    ({"active": None}, "Input should be a valid boolean"),
    # Decimal precision validation
    ({"purchasing_cost": 1.234}, "ensure that there are no more than 2 decimal places"),
    ({"unit_amount": 1.234}, "ensure that there are no more than 2 decimal places"),
    # Unit of measure validation
    ({"unit_of_measure": "invalid"}, "Input should be 'g', 'lbs', 'c', 'oz', 'fl oz', 'L', 'pt' or 'qt'"),
    # Allergens format validation
    ({"allergens": "not,valid,123"}, "Allergens must be words separated by commas"),
])
async def test_ingredient_validation_errors(async_client, invalid_data, expected_error):
    """Test validation errors for each validation rule."""
    # Start with valid data and override with invalid field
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

