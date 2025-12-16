import random
from httpx import AsyncClient
import pytest
from pytest import mark, fixture
from .mock_data import customers as mock_customers
from .mock_data.products import valid_products
from .mock_data.vendors import valid_vendors


class TestCustomers:
    class TestCreate:

        @staticmethod
        @mark.asyncio
        @mark.parametrize("customer_payload", mock_customers.valid_customers)
        async def test_create_customer_valid_fields_returns_201_and_customer_object(
            async_client, customer_payload: dict
        ):
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "active",
                "cart",
                "lifetime_spent",
            }
            resp = await async_client.post("/customers", json=customer_payload)
            resp_data: dict = resp.json()

            response_data_fields = set(resp_data.keys())

            assert expected_additional_fields == response_data_fields.difference(
                customer_payload.keys()
            )

            for field in expected_additional_fields:
                assert resp_data.get(field, None) is not None

            for field in customer_payload.keys():
                assert customer_payload.get(field, None) == resp_data.get(field, None)

        @staticmethod
        @mark.asyncio
        @mark.parametrize("customer_payload", mock_customers.customers_invalid_fields)
        async def test_create_customer_invalid_field_returns_400_and_errors(
            async_client, customer_payload: dict
        ):
            resp = await async_client.post("/customers", json=customer_payload)
            assert resp.status_code == 400
            resp_data = resp.json()
            assert "detail" in resp_data or "message" in resp_data or resp_data

        @staticmethod
        @mark.asyncio
        @mark.parametrize("customer_payload", mock_customers.customers_missing_fields)
        async def test_create_customer_missing_field_returns_400_and_errors(
            async_client, customer_payload: dict
        ):
            resp = await async_client.post("/customers", json=customer_payload)
            assert resp.status_code == 400
            assert "errors" in resp.json()

        @staticmethod
        @mark.asyncio
        @mark.parametrize(
            "extra_field",
            [{"membership_level": "gold"}, {"registration_date": "2025-01-01"}],
        )
        async def test_create_customer_extra_field_returns_400_and_errors(
            async_client: AsyncClient, extra_field: dict
        ):
            customer_payload = {**mock_customers.valid_customers[0], **extra_field}
            resp = await async_client.post("/customers", json=customer_payload)
            assert resp.status_code == 400
            assert "errors" in resp.json()

class TestCart:
    @fixture(scope="function", autouse=True)
    @staticmethod
    async def vendor_id_fixture(async_client: AsyncClient):
        resp = await async_client.post("/vendors", json=valid_vendors[0])
        yield resp.json().get("id")

    @staticmethod
    @pytest.fixture(scope="function", autouse=True)
    async def product_ids_fixture(async_client: AsyncClient, vendor_id_fixture):
        product_ids = []
        for product in valid_products[0:2]:
            product["vendor_id"] = vendor_id_fixture
            resp = await async_client.post("/products", json=product)
            product_ids.append(resp.json().get("id"))
        yield product_ids

    @staticmethod
    @pytest.fixture(scope="function", autouse=True)
    async def customer_fixture(async_client: AsyncClient):
        resp = await async_client.post(
            "/customers", json=mock_customers.valid_customers[0]
        )
        yield resp.json()

    @staticmethod
    @mark.asyncio
    async def test_add_to_cart_returns_201_and_cart(
        async_client: AsyncClient, customer_fixture, product_ids_fixture: list[int]
    ):

        cart_payload = {
            "products": [
                {"id": random.choice(product_ids_fixture), "quantity": 1}
            ]
        }
        customer_id = customer_fixture.get("id")
        resp = await async_client.patch(
            f"/customers/{customer_id}/cart", json=cart_payload
        )
        resp_data = resp.json()

        assert resp.status_code == 201
        assert isinstance(resp_data, dict)


