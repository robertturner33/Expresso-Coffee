from httpx import AsyncClient
from pytest import mark
from .mock_data import products as mock_products


class TestProducts:
    
    @staticmethod
    @mark.asyncio
    @mark.parametrize("product_payload", mock_products.valid_products)
    async def test_create_product_valid_fields_returns_201_and_product_object(async_client, product_payload: dict):
        expected_additional_fields = {
            "id",
            "created_at",
            "updated_at",
            "active",
            "sale_price"
        }
        resp = await async_client.post("/products", json=product_payload)
        resp_data:dict = resp.json()

        reponse_data_fields = set(resp_data.keys())
        
        assert resp.status_code == 201
        assert expected_additional_fields == reponse_data_fields.difference(product_payload.keys())

        for field in expected_additional_fields:
            assert resp_data.get(field, None) is not None

        for field in product_payload.keys():
            assert product_payload.get(field, None) == resp_data.get(field, None)

    @staticmethod
    @mark.asyncio
    @mark.parametrize("product_payload", mock_products.products_invalid_fields)
    async def test_create_product_invalid_field_returns_400( async_client, product_payload: dict):
        resp = await async_client.post("/products", json=product_payload)
        assert resp.status_code == 400
        resp_data = resp.json()
        assert "detail" in resp_data or "message" in resp_data or resp_data

    @staticmethod
    @mark.asyncio
    @mark.parametrize("product_payload", mock_products.products_missing_fields)
    async def test_create_product_missing_field_returns_400(async_client, product_payload: dict):
        resp = await async_client.post("/products", json=product_payload)
        assert resp.status_code == 400
        assert "errors" in resp.json()
        
    @staticmethod
    @mark.asyncio
    @mark.parametrize("extra_field", [{"stock_count": 100}, {"expiration_date": "2025-12-31"}])
    async def test_create_product_extra_field_returns_400(async_client: AsyncClient, extra_field: dict):
        product_payload = {**mock_products.valid_products[0], **extra_field}
        resp = await async_client.post("/products", json=product_payload)
        assert resp.status_code == 400
        assert "errors" in resp.json()