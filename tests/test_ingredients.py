# tests/test_ingredients.py
import pytest
from fastapi import status

@pytest.mark.parametrize(
    "ingredient_payload",
    [
        {
            "name": "Flour",
            "active": True,
            "purchasing_cost": 5.0,
            "unit_amount": 1.0,
            "unit_of_measure": "kg",
            "allergens": None,
        },
        {
            "name": "Sugar",
            "active": True,
            "purchasing_cost": 3.0,
            "unit_amount": 2.0,
            "unit_of_measure": "kg",
            "allergens": None,
        },
    ],
)
def test_create_and_list_ingredients(client, ingredient_payload):
    # Create ingredient
    response = client.post("/ingredients/", json=ingredient_payload)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["name"] == ingredient_payload["name"]
    assert "id" in data

    # List ingredients
    list_response = client.get("/ingredients/")
    assert list_response.status_code == status.HTTP_200_OK
    ingredients = list_response.json()
    assert any(i["name"] == ingredient_payload["name"] for i in ingredients)


def test_duplicate_ingredient(client):
    ingredient_payload = {
        "name": "Salt",
        "active": True,
        "purchasing_cost": 2.0,
        "unit_amount": 1.0,
        "unit_of_measure": "kg",
        "allergens": None,
    }

    # First creation should succeed
    response1 = client.post("/ingredients/", json=ingredient_payload)
    assert response1.status_code == status.HTTP_200_OK
    data1 = response1.json()
    assert data1["name"] == "Salt"

    # Second creation should fail with 400
    response2 = client.post("/ingredients/", json=ingredient_payload)
    assert response2.status_code == status.HTTP_400_BAD_REQUEST
    data2 = response2.json()
    assert "already exists" in data2["detail"]
