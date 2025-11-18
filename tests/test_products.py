import pprint
from pytest import mark, fixture
from httpx import AsyncClient
from .mock_data import mock_products

@fixture(scope='function', autouse=True)
async def vendor_id(async_client):
    vendor = {
        "company_name": "My Vendor name",
        "addresses": [{
            "street": "980 Distribution Pkwy",
            "city": "Cincinnati",
            "state": "OH",
            "zip": "45202",
        }],
        "contacts": [{
            "name": "Maria Kensington",
            "phone": "624.555.2390",
            "email": "maria.rodriguez@myfarmtools.com",
            "title": "Sales Representative",
        }],
    }
    res = await async_client.post("/vendors", json=vendor)
    res_data = res.json()
    pprint.pprint(res_data)
    yield int(res_data.get('id'))

class TestProductAPI:
    @staticmethod
    @mark.asyncio
    @mark.parametrize("product_payload", mock_products.valid_products)
    async def test_create_product_valid_fields_returns_201_and_product_object(
        async_client: AsyncClient, 
        product_payload: dict,
        ):

        expected_additional_fields = {
            "id"
            "created_at",
            "updated_at",
        }
        resp = await async_client.post("/products", json=product_payload)
        resp_data:dict = resp.json()

        reponse_data_fields = set(resp_data.keys())
        
        assert expected_additional_fields == reponse_data_fields.difference(product_payload.keys())

        for field in expected_additional_fields:
            assert resp_data.get(field, None) is not None

        for field in product_payload.keys():
            assert product_payload.get(field, None) == resp_data.get(field, None)

    
    @staticmethod
    @mark.asyncio
    @mark.parametrize("product_payload", mock_products.products_invalid_fields)
    async def test_create_product_invalid_field_returns_400(
        async_client: AsyncClient, 
        product_payload: dict
    ):
        resp = await async_client.post("/products", json=product_payload)
        assert resp.status_code == 400
        resp_data = resp.json()
        
        assert "detail" in resp_data or "message" in resp_data or resp_data

    @staticmethod
    @mark.asyncio
    @mark.parametrize("product_payload", mock_products.products_missing_fields)
    async def test_create_product_missing_field_returns_400(
        async_client: AsyncClient, product_payload: dict
    ):
        resp = await async_client.post("/products", json=product_payload)
        assert resp.status_code == 400
        assert "errors" in resp.json()
        

    @staticmethod
    @mark.asyncio
    @mark.parametrize(
        "extra_field", [{"stock_count": 100}, {"expiration_date": "2025-12-31"}]
    )
    async def test_create_product_extra_field_returns_400(
        async_client: AsyncClient, extra_field: dict
    ):
        product_payload = {**mock_products.valid_products[0], **extra_field}
        resp = await async_client.post("/products", json=product_payload)
        assert resp.status_code == 400
        assert "errors" in resp.json()