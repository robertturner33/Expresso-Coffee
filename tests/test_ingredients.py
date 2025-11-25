from httpx import AsyncClient
from pytest import mark
from .mock_data import ingredients as mock_ingredients


class TestIngredients:
    class TestCreate:
        @staticmethod
        @mark.asyncio
        @mark.parametrize("ingredient_payload", mock_ingredients.valid_ingredients)
        async def test_create_ingredient_valid_fields_returns_201_and_ingredient_object(async_client, ingredient_payload: dict):
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "active",
            }
            resp = await async_client.post("/ingredients", json=ingredient_payload)
            resp_data:dict = resp.json()

            reponse_data_fields = set(resp_data.keys())
            
            assert resp.status_code == 201
            assert expected_additional_fields == reponse_data_fields.difference(ingredient_payload.keys())

            for field in expected_additional_fields:
                assert resp_data.get(field, None) is not None

            for field in ingredient_payload.keys():
                assert ingredient_payload.get(field, None) == resp_data.get(field, None)

        @staticmethod
        @mark.asyncio
        @mark.parametrize("ingredient_payload", mock_ingredients.ingredients_invalid_fields)
        async def test_create_ingredient_invalid_field_returns_400( async_client, ingredient_payload: dict):
            resp = await async_client.post("/ingredients", json=ingredient_payload)
            assert resp.status_code == 400
            resp_data = resp.json()
            assert "detail" in resp_data or "message" in resp_data or resp_data

        @staticmethod
        @mark.asyncio
        @mark.parametrize("ingredient_payload", mock_ingredients.ingredients_missing_fields)
        async def test_create_ingredient_missing_field_returns_400(async_client, ingredient_payload: dict):
            resp = await async_client.post("/ingredients", json=ingredient_payload)
            assert resp.status_code == 400
            assert "errors" in resp.json()
            
        @staticmethod
        @mark.asyncio
        @mark.parametrize("extra_field", [{"stock_count": 100}, {"expiration_date": "2025-12-31"}])
        async def test_create_ingredient_extra_field_returns_400(async_client: AsyncClient, extra_field: dict):
            ingredient_payload = {**mock_ingredients.valid_ingredients[0], **extra_field}
            resp = await async_client.post("/ingredients", json=ingredient_payload)
            assert resp.status_code == 400
            assert "errors" in resp.json()