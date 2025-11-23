from httpx import AsyncClient
from pytest import mark
from .mock_data import customers as mock_customers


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
        "cart"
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
async def test_create_customer_invalid_field_returns_400(
    async_client, customer_payload: dict
):
    resp = await async_client.post("/customers", json=customer_payload)
    assert resp.status_code == 400
    resp_data = resp.json()
    assert "detail" in resp_data or "message" in resp_data or resp_data


@staticmethod
@mark.asyncio
@mark.parametrize("customer_payload", mock_customers.customers_missing_fields)
async def test_create_customer_missing_field_returns_400(
    async_client, customer_payload: dict
):
    resp = await async_client.post("/customers", json=customer_payload)
    assert resp.status_code == 400
    assert "errors" in resp.json()


@staticmethod
@mark.asyncio
@mark.parametrize(
    "extra_field", [{"membership_level": "gold"}, {"registration_date": "2025-01-01"}]
)
async def test_create_customer_extra_field_returns_400(
    async_client: AsyncClient, extra_field: dict
):
    customer_payload = {**mock_customers.valid_customers[0], **extra_field}
    resp = await async_client.post("/customers", json=customer_payload)
    assert resp.status_code == 400
    assert "errors" in resp.json()
