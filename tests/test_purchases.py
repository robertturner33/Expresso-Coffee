from random import choice
from httpx import AsyncClient
from pytest import fixture, mark
from .mock_data.vendors import valid_vendors
from .mock_data.products import valid_products
from .mock_data.customers import valid_customers
from .mock_data.gift_cards import valid_gift_cards
from .mock_data.promo_codes import valid_promo_codes
from .mock_data import purchases


class TestPurchase:

    @staticmethod
    @fixture(scope="class", autouse=True)
    async def vendor_id_fixture(async_client: AsyncClient):
        resp = await async_client.post("/vendors", json=valid_vendors[0])
        yield resp.json().get("id")

    @staticmethod
    @fixture(scope="class", autouse=True)
    async def product_ids_fixture(async_client: AsyncClient, vendor_id_fixture):
        product_ids = []
        for product in valid_products[0:2]:
            product["vendor_id"] = vendor_id_fixture
            resp = await async_client.post("/products", json=product)
            product_ids.append(resp.json().get("id"))
        yield product_ids

    class TestCreate:
        @staticmethod
        @fixture(scope="class", autouse=True)
        async def gift_card_id_fixture(async_client: AsyncClient):
            resp = await async_client.post("/giftcards", json=valid_gift_cards[0])
            yield resp.json().get("id")

        @staticmethod
        @fixture(scope="class", autouse=True)
        async def promo_code_id_fixture(async_client: AsyncClient):
            resp = await async_client.post("/promos", json=valid_promo_codes[0])
            yield resp.json().get("id")

        @staticmethod
        @mark.asyncio
        @mark.parametrize("purchase_payload", purchases.valid_purchases)
        async def test_create_purchase_returns_201(
            async_client: AsyncClient, purchase_payload, product_ids_fixture
        ):
            """
            Simple POST test for /purchases endpoint — no validation checks.
            """
            optional_fields = {
                "promo_code_id",
                "gift_card_id",
                "customer_id",
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
            }
            purchase_payload = purchase_payload.copy()

            purchase_payload["products"] = [
                {
                    "product_id": choice(product_ids_fixture),
                    "quantity": choice([1, 2, 3]),
                }
            ]

            resp = await async_client.post("/purchases", json=purchase_payload)
            resp_data: dict = resp.json()

            response_data_fields = set(resp_data.keys())

            assert expected_additional_fields == response_data_fields.difference(
                purchase_payload.keys(), optional_fields
            )
            assert len(
                payload_products := sorted(
                    purchase_payload.pop("products"), key=lambda x: x["product_id"]
                )
            ) == len(
                resp_products := sorted(resp_data["products"], key=lambda x: x["id"])
            )

            for idx, resp_product in enumerate(resp_products):
                assert payload_products[idx]["product_id"] == resp_product["id"]
                assert payload_products[idx]["quantity"] == resp_product["quantity"]

            for field in expected_additional_fields:
                assert resp_data.get(field, None) is not None

            for field in purchase_payload.keys():
                assert purchase_payload.get(field, None) == resp_data.get(field, None)

        @staticmethod
        @fixture(scope="class", autouse=True)
        async def customer_id_fixture(async_client: AsyncClient):
            resp = await async_client.post("/customers", json=valid_customers[0])
            yield resp.json().get("id")

        @staticmethod
        @mark.asyncio
        async def test_create_purchase_with_existing_customer_returns_201(
            async_client: AsyncClient, customer_id_fixture, product_ids_fixture
        ):
            purchase_payload = purchases.valid_purchases[0].copy()
            optional_fields = {
                "promo_code_id",
                "gift_card_id",
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
            }

            purchase_payload["products"] = [
                {
                    "product_id": choice(product_ids_fixture),
                    "quantity": choice([1, 2, 3]),
                }
            ]
            purchase_payload["customer_id"] = customer_id_fixture

            resp = await async_client.post("/purchases", json=purchase_payload)
            resp_data: dict = resp.json()

            response_data_fields = set(resp_data.keys())

            assert expected_additional_fields == response_data_fields.difference(
                purchase_payload.keys(), optional_fields
            )
            assert len(
                payload_products := sorted(
                    purchase_payload.pop("products"), key=lambda x: x["product_id"]
                )
            ) == len(
                resp_products := sorted(resp_data["products"], key=lambda x: x["id"])
            )

            for idx, resp_product in enumerate(resp_products):
                assert payload_products[idx]["product_id"] == resp_product["id"]
                assert payload_products[idx]["quantity"] == resp_product["quantity"]

            for field in expected_additional_fields:
                assert resp_data.get(field, None) is not None

            for field in purchase_payload.keys():
                assert purchase_payload.get(field, None) == resp_data.get(field, None)
        
        @staticmethod
        @mark.asyncio
        async def test_get_nonexistent_customer_returns_500(async_client: AsyncClient, product_ids_fixture):
            purchase_payload = purchases.valid_purchases[0].copy()
            purchase_payload["products"] = [
                {
                    "product_id": choice(product_ids_fixture),
                    "quantity": choice([1, 2, 3]),
                }
            ]
            purchase_payload["customer_id"] = 99999

            resp = await async_client.post("/purchases", json=purchase_payload)
            assert resp.status_code == 500
            assert "errors" in resp.json()

        # arrange, act, assert
        @staticmethod
        @mark.asyncio
        @mark.parametrize("purchase_payload", purchases.purchases_invalid_fields)
        async def test_create_purchase_invalid_field_returns_400_and_errors(
            async_client: AsyncClient, purchase_payload
        ):
            resp = await async_client.post("/purchases", json=purchase_payload)
            assert resp.status_code == 400
            assert "errors" in resp.json()

        @staticmethod
        @mark.asyncio
        @mark.parametrize("purchase_payload", purchases.purchases_missing_fields)
        async def test_create_purchase_missing_field_returns_400_and_errors(
            async_client: AsyncClient, purchase_payload
        ):
            resp = await async_client.post("/purchases", json=purchase_payload)
            assert resp.status_code == 400
            assert "errors" in resp.json()

        @staticmethod
        @mark.asyncio
        @mark.parametrize(
            "extra_field", [{"stock_count": 100}, {"expiration_date": "2025-12-31"}]
        )
        async def test_create_purchase_extra_field_returns_400(
            async_client: AsyncClient, extra_field: dict
        ):
            product_payload = {**purchases.valid_purchases[0], **extra_field}
            resp = await async_client.post("/purchases", json=product_payload)
            assert resp.status_code == 400
            assert "errors" in resp.json()

        @staticmethod
        @mark.asyncio
        async def test_create_purchase_with_existing_gift_card_returns_201(
            async_client: AsyncClient, gift_card_id_fixture, product_ids_fixture
        ):
            """
            Simple POST test for /purchases endpoint — no validation checks.
            """
            purchase_payload = purchases.valid_purchases[0].copy()
            optional_fields = {
                "promo_code_id",
                "customer_id",
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
            }

            purchase_payload["products"] = [
                {
                    "product_id": choice(product_ids_fixture),
                    "quantity": choice([1, 2, 3]),
                }
            ]
            purchase_payload["gift_card_id"] = gift_card_id_fixture

            resp = await async_client.post("/purchases", json=purchase_payload)
            resp_data: dict = resp.json()

            response_data_fields = set(resp_data.keys())

            assert expected_additional_fields == response_data_fields.difference(
                purchase_payload.keys(), optional_fields
            )
            assert len(
                payload_products := sorted(
                    purchase_payload.pop("products"), key=lambda x: x["product_id"]
                )
            ) == len(
                resp_products := sorted(resp_data["products"], key=lambda x: x["id"])
            )

            for idx, resp_product in enumerate(resp_products):
                assert payload_products[idx]["product_id"] == resp_product["id"]
                assert payload_products[idx]["quantity"] == resp_product["quantity"]

            for field in expected_additional_fields:
                assert resp_data.get(field, None) is not None

            for field in purchase_payload.keys():
                assert purchase_payload.get(field, None) == resp_data.get(field, None)
        
        @staticmethod
        @mark.asyncio
        async def test_get_nonexistent_gift_card_id_returns_500(async_client: AsyncClient, product_ids_fixture):
            purchase_payload = purchases.valid_purchases[0].copy()
            purchase_payload["products"] = [
                {
                    "product_id": choice(product_ids_fixture),
                    "quantity": choice([1, 2, 3]),
                }
            ]
            purchase_payload["gift_card_id"] = 99999

            resp = await async_client.post("/purchases", json=purchase_payload)
            assert resp.status_code == 500
            assert "errors" in resp.json()

        @staticmethod
        @mark.asyncio
        async def test_create_purchase_with_promo_code_id_returns_201(
            async_client: AsyncClient, promo_code_id_fixture, product_ids_fixture
        ):
            """
            Simple POST test for /purchases endpoint — no validation checks.
            """
            purchase_payload = purchases.valid_purchases[0].copy()
            optional_fields = {
                "gift_card_id",
                "customer_id",
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
            }

            purchase_payload["products"] = [
                {
                    "product_id": choice(product_ids_fixture),
                    "quantity": choice([1, 2, 3]),
                }
            ]
            purchase_payload["promo_code_id"] = promo_code_id_fixture

            resp = await async_client.post("/purchases", json=purchase_payload)
            resp_data: dict = resp.json()

            response_data_fields = set(resp_data.keys())

            assert expected_additional_fields == response_data_fields.difference(
                purchase_payload.keys(), optional_fields
            )
            assert len(
                payload_products := sorted(
                    purchase_payload.pop("products"), key=lambda x: x["product_id"]
                )
            ) == len(
                resp_products := sorted(resp_data["products"], key=lambda x: x["id"])
            )

            for idx, resp_product in enumerate(resp_products):
                assert payload_products[idx]["product_id"] == resp_product["id"]
                assert payload_products[idx]["quantity"] == resp_product["quantity"]

            for field in expected_additional_fields:
                assert resp_data.get(field, None) is not None

            for field in purchase_payload.keys():
                assert purchase_payload.get(field, None) == resp_data.get(field, None)

        @staticmethod
        @mark.asyncio
        async def test_get_nonexistent_promo_code_id_returns_500(async_client: AsyncClient, product_ids_fixture):
            purchase_payload = purchases.valid_purchases[0].copy()
            purchase_payload["products"] = [
                {
                    "product_id": choice(product_ids_fixture),
                    "quantity": choice([1, 2, 3]),
                }
            ]
            purchase_payload["promo_code_id"] = 99999

            resp = await async_client.post("/purchases", json=purchase_payload)
            assert resp.status_code == 500
            assert "errors" in resp.json()

    class TestGet:
        
        @staticmethod
        @fixture(scope="class", autouse=True)
        async def purchase_id_fixture(async_client: AsyncClient, product_ids_fixture):
            purchase_payload = purchases.valid_purchases[0].copy()
            purchase_payload["products"] = [
                {"product_id": product_ids_fixture[0], "quantity": 1}
            ]
            resp = await async_client.post("/purchases", json=purchase_payload)
            yield resp.json().get("id")

        @staticmethod
        @mark.asyncio
        async def test_get_purchase_by_id_returns_200_and_purchase_object(
            async_client: AsyncClient, purchase_id_fixture
        ):
            optional_fields = {
                "promo_code_id",
                "gift_card_id",
                "customer_id",
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
                "products",
                "payment_method",
            }
            resp = await async_client.get(f"/purchases/{purchase_id_fixture}")
            assert resp.status_code == 200
            assert (
                len(
                    set.difference(
                        set(resp.json().keys()),
                        optional_fields,
                        expected_additional_fields,
                    )
                )
                == 0
            )

        @staticmethod
        @mark.asyncio
        async def test_get_purchase_by_nonexistent_id_returns_404_and_error(
            async_client: AsyncClient):
            resp = await async_client.get(f"/purchases/0")
            assert resp.status_code == 404
            assert resp.json() == "Purchase with id '0' was not found."
