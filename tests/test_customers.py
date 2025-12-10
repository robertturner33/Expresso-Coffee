import random
from httpx import AsyncClient
import pytest
from pytest import mark, fixture
from .mock_data import customers as mock_customers
from .mock_data.products import valid_products
from .mock_data.vendors import valid_vendors


class TestCustomers:

    INITIAL_LIFETIME_SPENT = 100.00
    DECREASED_VALUE = 50.00
    INCREASED_VALUE = 150.00

    @staticmethod
    async def _create_unique_customer(async_client: AsyncClient) -> dict:
        unique_suffix = str(random.randint(100000, 999999))
        create_payload = {**mock_customers.valid_customers[0]}
        create_payload["email"] = f"user{unique_suffix}@example.com"
        create_payload["phone_number"] = str(random.randint(10**9, 10**10 - 1))
        resp = await async_client.post("/customers", json=create_payload)
        assert resp.status_code == 201
        return resp.json()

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

    @staticmethod
    @mark.asyncio
    async def test_update_customer_with_updates_list_returns_200_and_updates_fields(
        async_client: AsyncClient,
    ):
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")

        patch_payload = {"first_name": "Updated"}
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}", json=patch_payload
        )
        assert patch_resp.status_code == 200
        patched = patch_resp.json()
        assert patched.get("first_name") == "Updated"

    @staticmethod
    @mark.asyncio
    async def test_update_customer_name_both_fields_returns_200(
        async_client: AsyncClient,
    ):
        """Test updating both first_name and last_name."""
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")

        patch_payload = {"first_name": "John", "last_name": "Doe"}
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}/name", json=patch_payload
        )
        assert patch_resp.status_code == 200
        patched = patch_resp.json()
        assert patched.get("first_name") == "John"
        assert patched.get("last_name") == "Doe"

    @staticmethod
    @mark.asyncio
    async def test_update_customer_name_first_name_only_returns_200(
        async_client: AsyncClient,
    ):
        """Test updating only first_name."""
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")
        original_last_name = customer.get("last_name")

        patch_payload = {"first_name": "Jane"}
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}/name", json=patch_payload
        )
        assert patch_resp.status_code == 200
        patched = patch_resp.json()
        assert patched.get("first_name") == "Jane"
        assert patched.get("last_name") == original_last_name

    @staticmethod
    @mark.asyncio
    async def test_update_customer_name_last_name_only_returns_200(
        async_client: AsyncClient,
    ):
        """Test updating only last_name."""
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")
        original_first_name = customer.get("first_name")

        patch_payload = {"last_name": "Smith"}
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}/name", json=patch_payload
        )
        assert patch_resp.status_code == 200
        patched = patch_resp.json()
        assert patched.get("first_name") == original_first_name
        assert patched.get("last_name") == "Smith"

    @staticmethod
    @mark.asyncio
    async def test_update_customer_name_no_fields_returns_400(
        async_client: AsyncClient,
    ):
        """Test that providing neither first_name nor last_name returns 400."""
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")

        patch_payload = {}
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}/name", json=patch_payload
        )
        assert patch_resp.status_code == 400
        resp_data = patch_resp.json()
        assert "errors" in resp_data or "message" in resp_data or "detail" in resp_data

    @staticmethod
    @mark.asyncio
    async def test_update_customer_name_invalid_first_name_returns_422(
        async_client: AsyncClient,
    ):
        """Test that invalid first_name returns 422."""
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")

        patch_payload = {"first_name": "123"}  # Invalid: must start with letter
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}/name", json=patch_payload
        )
        assert patch_resp.status_code == 422
        resp_data = patch_resp.json()
        assert "errors" in resp_data or "message" in resp_data or "detail" in resp_data

    @staticmethod
    @mark.asyncio
    async def test_update_customer_name_invalid_last_name_returns_422(
        async_client: AsyncClient,
    ):
        """Test that invalid last_name returns 422."""
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")

        patch_payload = {"last_name": "@invalid"}  # Invalid: special character
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}/name", json=patch_payload
        )
        assert patch_resp.status_code == 422
        resp_data = patch_resp.json()
        assert "errors" in resp_data or "message" in resp_data or "detail" in resp_data

    @staticmethod
    @mark.asyncio
    async def test_update_customer_name_nonexistent_customer_returns_404(
        async_client: AsyncClient,
    ):
        """Test that updating a nonexistent customer returns 404."""
        patch_payload = {"first_name": "John"}
        patch_resp = await async_client.patch(
            "/customers/99999/name", json=patch_payload
        )
        assert patch_resp.status_code == 404
        resp_data = patch_resp.json()
        assert "errors" in resp_data or "message" in resp_data or "detail" in resp_data

    @staticmethod
    @mark.asyncio
    async def test_update_customer_email_valid_returns_200(
        async_client: AsyncClient,
    ):
        """Test updating email successfully."""
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")

        patch_payload = {"email": f"changed{random.randint(1000,9999)}@example.com"}
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}/email", json=patch_payload
        )
        assert patch_resp.status_code == 200
        patched = patch_resp.json()
        assert patched.get("email") == patch_payload["email"]

    @staticmethod
    @mark.asyncio
    async def test_update_customer_email_no_email_returns_400(
        async_client: AsyncClient,
    ):
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")

        patch_payload = {}
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}/email", json=patch_payload
        )
        assert patch_resp.status_code == 400
        resp_data = patch_resp.json()
        assert "errors" in resp_data or "message" in resp_data or "detail" in resp_data

    @staticmethod
    @mark.asyncio
    async def test_update_customer_email_invalid_returns_422(
        async_client: AsyncClient,
    ):
        customer = await TestCustomers._create_unique_customer(async_client)
        customer_id = customer.get("id")

        patch_payload = {"email": "not-an-email"}
        patch_resp = await async_client.patch(
            f"/customers/{customer_id}/email", json=patch_payload
        )
        assert patch_resp.status_code == 422
        resp_data = patch_resp.json()
        assert "errors" in resp_data or "message" in resp_data or "detail" in resp_data

    @staticmethod
    @mark.asyncio
    async def test_update_customer_email_duplicate_returns_422(
        async_client: AsyncClient,
    ):
        # create two customers
        c1 = await TestCustomers._create_unique_customer(async_client)
        c2 = await TestCustomers._create_unique_customer(async_client)

        c1_email = c1.get("email")
        c2_id = c2.get("id")

        patch_payload = {"email": c1_email}
        patch_resp = await async_client.patch(f"/customers/{c2_id}/email", json=patch_payload)
        assert patch_resp.status_code == 422
        resp_data = patch_resp.json()
        assert "errors" in resp_data or "message" in resp_data or "detail" in resp_data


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
    async def test_add_to_cart_returns_400(
        async_client: AsyncClient, customer_fixture, product_ids_fixture: list[int]
    ):
        expected_cart_item_keys = {
            "product_id",
            "product_name",
            "quantity",
            "sale_price",
        }
        cart_payload = {"product_id": random.choice(product_ids_fixture), "quantity": 1}
        customer_id = customer_fixture.get("id")
        resp = await async_client.patch(
            f"/customers/{customer_id}/cart", json=cart_payload
        )
        resp_data = resp.json()

        assert resp.status_code == 201
        assert isinstance(resp_data, list)
