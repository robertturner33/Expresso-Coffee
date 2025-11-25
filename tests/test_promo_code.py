from httpx import AsyncClient
from pytest import mark
from .mock_data import promo_codes as mock_promo_codes


class TestPromoCodes:

    @staticmethod
    @mark.asyncio
    @mark.parametrize("promo_payload", mock_promo_codes.valid_promo_codes)
    async def test_create_promo_valid_fields_returns_201_and_promo_object(
        async_client: AsyncClient, promo_payload: dict
    ):
        expected_additional_fields = {
            "id",
            "created_at",
            "updated_at",
        }
        resp = await async_client.post("/promos", json=promo_payload)
        resp_data: dict = resp.json()

        response_data_fields = set(resp_data.keys())

        assert resp.status_code == 201
        assert expected_additional_fields == response_data_fields.difference(
            promo_payload.keys()
        )

        for field in expected_additional_fields:
            assert resp_data.get(field, None) is not None

        for field in promo_payload.keys():
            assert promo_payload.get(field, None) == resp_data.get(field, None)

    @staticmethod
    @mark.asyncio
    @mark.parametrize("promo_payload", mock_promo_codes.promo_codes_invalid_fields)
    async def test_create_promo_invalid_field_returns_400(
        async_client: AsyncClient, promo_payload: dict
    ):
        resp = await async_client.post("/promos", json=promo_payload)
        assert resp.status_code == 400
        resp_data = resp.json()
        assert "detail" in resp_data or "message" in resp_data or "errors" in resp_data

    @staticmethod
    @mark.asyncio
    @mark.parametrize("promo_payload", mock_promo_codes.promo_codes_missing_fields)
    async def test_create_promo_missing_field_returns_400(
        async_client: AsyncClient, promo_payload: dict
    ):
        resp = await async_client.post("/promos", json=promo_payload)
        assert resp.status_code == 400
        assert "errors" in resp.json()

    @staticmethod
    @mark.asyncio
    @mark.parametrize(
        "extra_field", [{"discount_code": "XYZ"}, {"expiration_count": 100}]
    )
    async def test_create_promo_extra_field_returns_400(
        async_client: AsyncClient, extra_field: dict
    ):
        promo_payload = {**mock_promo_codes.valid_promo_codes[0], **extra_field}
        resp = await async_client.post("/promos", json=promo_payload)
        assert resp.status_code == 400
        assert "errors" in resp.json()

    @staticmethod
    @mark.asyncio
    async def test_get_promo_by_name_returns_200_and_promo_object(
        async_client: AsyncClient,
    ):
        promo_payload = mock_promo_codes.promo_codes_for_get_tests[0]
        create_resp = await async_client.post("/promos", json=promo_payload)
        assert create_resp.status_code == 201
        created_promo = create_resp.json()

        resp = await async_client.get(f"/promos/name/{promo_payload['name']}")
        resp_data = resp.json()

        assert resp.status_code == 200
        assert resp_data["id"] == created_promo["id"]
        assert resp_data["name"] == promo_payload["name"]
        assert resp_data["description"] == promo_payload["description"]

    @staticmethod
    @mark.asyncio
    async def test_get_promo_by_id_returns_200_and_promo_object(
        async_client: AsyncClient,
    ):
        promo_payload = mock_promo_codes.promo_codes_for_get_tests[1]
        create_resp = await async_client.post("/promos", json=promo_payload)
        assert create_resp.status_code == 201
        created_promo = create_resp.json()

        resp = await async_client.get(f"/promos/{created_promo['id']}")
        resp_data = resp.json()

        assert resp.status_code == 200
        assert resp_data["id"] == created_promo["id"]
        assert resp_data["name"] == promo_payload["name"]
        assert resp_data["description"] == promo_payload["description"]

    @staticmethod
    @mark.asyncio
    async def test_get_promo_not_found_returns_404(
        async_client: AsyncClient,
    ):
        resp = await async_client.get("/promos/name/NONEXISTENT")
        assert resp.status_code == 404
        resp_data = resp.json()
        assert "detail" in resp_data or "message" in resp_data
