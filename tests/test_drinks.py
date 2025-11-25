from httpx import AsyncClient
from pytest import fixture, mark
from .mock_data import drinks as mock_drinks
from .mock_data.ingredients import valid_ingredients


class TestDrinks:
#Before setting up driks test you need some ingrdients. 
    @staticmethod
    @fixture(scope="class", autouse=True)
    async def ingredient_ids_fixture(async_client: AsyncClient):
        ingredient_ids = []
        for ing in valid_ingredients[0:2]:
            resp = await async_client.post( "/ingredients", json=ing)
            
            ingredient_ids.append(resp.json().get('id'))
        yield ingredient_ids

#These ingredient ids can be used anywhere in this class  

@mark.asyncio
@mark.parametrize('drink_payload', mock_drinks.valid_drinks)
async def test_create_drink_returns_201_with_expected_drink_object(async_client, drink_payload, ingredient_ids_fixture):
    drink_payload['ingredients'] = [
            {
                "id": ingredient_ids_fixture[0],
                "quantity": 1
            },
            {
                "id": ingredient_ids_fixture[1],
                "quantity": 1
            }
        ]

    expected_additional_fields = {
        "id",
        "created_at",
        "updated_at",
        "active",
        "sale_price"
    }
    resp = await async_client.post("/drinks", json=drink_payload)
    resp_data:dict = resp.json()

    reponse_data_fields = set(resp_data.keys())
    
    assert resp.status_code == 201
    assert expected_additional_fields == reponse_data_fields.difference(drink_payload.keys())

    for field in expected_additional_fields:
        assert resp_data.get(field, None) is not None

    for field in drink_payload.keys():
        assert drink_payload.get(field, None) == resp_data.get(field, None)


    @staticmethod
    @mark.asyncio
    @mark.parametrize("drink_payload", mock_drinks.drinks_invalid_fields)
    async def test_create_drink_invalid_field_returns_400( async_client, drink_payload: dict):
        resp = await async_client.post("/drinks", json=drink_payload)
        assert resp.status_code == 400
        resp_data = resp.json()
        assert "detail" in resp_data or "message" in resp_data or resp_data

    @staticmethod
    @mark.asyncio
    @mark.parametrize("drink_payload", mock_drinks.drinks_missing_fields)
    async def test_create_drink_missing_field_returns_400(async_client, drink_payload: dict):
        resp = await async_client.post("/drinks", json=drink_payload)
        assert resp.status_code == 400
        assert "errors" in resp.json()
        
    @staticmethod
    @mark.asyncio
    @mark.parametrize("extra_field", [{"stock_count": 100}, {"expiration_date": "2025-12-31"}])
    async def test_create_drink_extra_field_returns_400(async_client: AsyncClient, extra_field: dict):
        drink_payload = {**mock_drinks.valid_drinks[0], **extra_field}
        resp = await async_client.post("/drinks", json=drink_payload)
        assert resp.status_code == 400
        assert "errors" in resp.json()
