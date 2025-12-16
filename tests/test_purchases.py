from random import choice
from httpx import AsyncClient
from pytest import fixture, mark
from .mock_data.vendors import valid_vendors
from .mock_data.products import valid_products
from .mock_data.customers import valid_customers
from .mock_data.gift_cards import valid_gift_cards
from .mock_data.promo_codes import valid_promo_codes
from .mock_data.ingredients import valid_ingredients
from .mock_data.drinks import valid_drinks
from .mock_data import purchases


class TestPurchase:

    @staticmethod
    @fixture(scope="class", autouse=True)
    async def vendor_id_fixture(async_client: AsyncClient):
        resp = await async_client.post("/vendors", json=valid_vendors[0])
        yield resp.json().get("id")

    @staticmethod
    @fixture(scope="class", autouse=True)
    async def ingredient_fixture(async_client: AsyncClient):
        ingredient = valid_ingredients[0].copy()
        resp = await async_client.post("/ingredients", json=ingredient)
        yield resp.json()

    @staticmethod
    @fixture(scope="class", autouse=True)
    async def drink_fixture(async_client: AsyncClient, ingredient_fixture):
        drink = valid_drinks[0].copy()
        drink["ingredients"] = [
            {"id": ingredient_fixture.get('id'), "quantity": 2}
        ]
        resp = await async_client.post("/drinks", json=drink)
        yield resp.json()
    
    @staticmethod
    @fixture(scope="class", autouse=True)
    async def gift_card_fixture(async_client: AsyncClient):
        resp = await async_client.post("/giftcards", json=valid_gift_cards[0])
        yield resp.json()

    @staticmethod
    @fixture(scope="class", autouse=True)
    async def promo_code_id_fixture(async_client: AsyncClient):
        resp = await async_client.post("/promos", json=valid_promo_codes[0])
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
        @mark.asyncio
        @mark.parametrize("purchase_payload", purchases.valid_purchases)
        async def test_create_purchase_returns_201_and_purchase_obj(
            async_client: AsyncClient, purchase_payload, product_ids_fixture, drink_fixture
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
                    "id": choice(product_ids_fixture),
                    "quantity": choice([1, 2, 3]),
                }
            ]
            purchase_payload["drinks"] = [
                {
                    "id": drink_fixture.get("id"),
                    "quantity": choice([1, 2]),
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
                    purchase_payload.pop("products"), key=lambda x: x["id"]
                )
            ) == len(
                resp_products := sorted(resp_data["products"], key=lambda x: x["id"])
            )

            assert len(
                payload_drinks := sorted(
                    purchase_payload.pop("drinks"), key=lambda x: x["id"]
                )
            ) == len(
                resp_drinks := sorted(resp_data["drinks"], key=lambda x: x["id"])
            )

            for idx, resp_product in enumerate(resp_products):
                assert payload_products[idx]["id"] == resp_product["id"]
                assert payload_products[idx]["quantity"] == resp_product["quantity"]

            for idx, resp_drink in enumerate(resp_drinks):
                assert payload_drinks[idx]["id"] == resp_drink["id"]
                assert payload_drinks[idx]["quantity"] == resp_drink["quantity"]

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
                "drinks"
                
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
            }

            purchase_payload["products"] = [
                {
                    "id": choice(product_ids_fixture),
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
                    purchase_payload.pop("products"), key=lambda x: x["id"]
                )
            ) == len(
                resp_products := sorted(resp_data["products"], key=lambda x: x["id"])
            )

            for idx, resp_product in enumerate(resp_products):
                assert payload_products[idx]["id"] == resp_product["id"]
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
                    "id": choice(product_ids_fixture),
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
            async_client: AsyncClient, gift_card_fixture, product_ids_fixture
        ):
            """
            Simple POST test for /purchases endpoint — no validation checks.
            """
            purchase_payload = purchases.valid_purchases[0].copy()
            optional_fields = {
                "promo_code_id",
                "customer_id",
                "drinks"
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
            }

            purchase_payload["products"] = [
                {
                    "id": choice(product_ids_fixture),
                    "quantity": choice([1, 2, 3]),
                }
            ]
            purchase_payload["gift_card_id"] = gift_card_fixture["id"]

            resp = await async_client.post("/purchases", json=purchase_payload)
            resp_data: dict = resp.json()

            response_data_fields = set(resp_data.keys())

            assert expected_additional_fields == response_data_fields.difference(
                purchase_payload.keys(), optional_fields
            )
            assert len(
                payload_products := sorted(
                    purchase_payload.pop("products"), key=lambda x: x["id"]
                )
            ) == len(
                resp_products := sorted(resp_data["products"], key=lambda x: x["id"])
            )

            for idx, resp_product in enumerate(resp_products):
                assert payload_products[idx]["id"] == resp_product["id"]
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
                    "id": choice(product_ids_fixture),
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
                "drinks"
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
            }

            purchase_payload["products"] = [
                {
                    "id": choice(product_ids_fixture),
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
                    purchase_payload.pop("products"), key=lambda x: x["id"]
                )
            ) == len(
                resp_products := sorted(resp_data["products"], key=lambda x: x["id"])
            )

            for idx, resp_product in enumerate(resp_products):
                assert payload_products[idx]["id"] == resp_product["id"]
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
                    "id": choice(product_ids_fixture),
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
        async def purchases_fixture(async_client: AsyncClient, product_ids_fixture, gift_card_fixture):
            _purchases: list[dict] = []
            for idx, purchase_payload in enumerate(purchases.valid_purchases):
                _purchase_payload = purchase_payload.copy()
                _purchase_payload["products"] = [
                    {"id": product_ids_fixture[0], "quantity": 1}
                ]
                if idx % 2 == 0:
                    _purchase_payload["gift_card_id"] = gift_card_fixture["id"]
                
                resp = await async_client.post("/purchases", json=_purchase_payload)
                _purchases.append(resp.json())
            yield _purchases

        @staticmethod
        @mark.asyncio
        async def test_get_purchase_by_id_returns_200_and_purchase_object(
            async_client: AsyncClient, purchases_fixture
        ):
            optional_fields = {
                "promo_code_id",
                "gift_card_id",
                "customer_id",
                "drinks"
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
                "products",
                "payment_method",
            }
            test_id = purchases_fixture[0]['id']
            resp = await async_client.get(f"/purchases/{test_id}")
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
            assert "errors" in resp.json()

        @staticmethod
        @mark.asyncio
        async def test_bulk_get_purchases_returns_200_and_list_of_purchase_objects(
            async_client: AsyncClient, purchases_fixture
        ):
            resp = await async_client.get(f"/purchases")
            resp_data = resp.json()
            assert resp.status_code == 200
            assert isinstance(resp_data, list)
            assert resp_data == purchases_fixture

        @staticmethod
        @mark.asyncio
        async def test_bulk_get_purchases_filtered_by_gift_card_code_returns_200_and_list_of_purchase_objects(
            async_client: AsyncClient, purchases_fixture, gift_card_fixture
        ):
            expected_purchases = [p for p in purchases_fixture if p.get("gift_card_id") == gift_card_fixture["id"]]
            resp = await async_client.get(f"/purchases", params={"gift_card_code": gift_card_fixture["code"]})
            resp_data = resp.json()
            assert resp.status_code == 200
            assert resp.status_code == 200
            assert isinstance(resp_data, list)
            assert resp_data == expected_purchases

        @staticmethod
        @mark.asyncio
        async def test_bulk_get_purchases_filtered_gift_card_code_no_matching_purchases_returns_200_and_empty_list(
            async_client: AsyncClient
        ):
            resp = await async_client.get(f"/purchases", params={"gift_card_code": "NONEXISTENTCODE"})
            resp_data = resp.json()
            assert resp.status_code == 200
            assert resp.status_code == 200
            assert isinstance(resp_data, list)
            assert resp_data == []
        
    class TestUpdate:
        @staticmethod
        @mark.asyncio
        @mark.parametrize("purchase_payload", purchases.valid_purchases)
        async def test_update_purchase_returns_200_and_updates_purchase_obj(
            async_client: AsyncClient, purchase_payload, product_ids_fixture, drink_fixture
        ):
            """
            Simple PATCH test for /purchases/{id} endpoint — no validation checks.
            Ensures quantities in purchase_products / purchase_drinks are updated.
            """
            optional_fields = {
                "promo_code_id",
                "gift_card_id",
                "customer_id",
                "drinks",
                "payment_method"
            }
            expected_additional_fields = {
                "id",
                "created_at",
                "updated_at",
                "purchase_total",
            }

            create_payload = purchase_payload.copy()

            create_payload["products"] = [
                {"id": choice(product_ids_fixture), "quantity": choice([1, 2, 3])}
            ]
            create_payload["drinks"] = [
                {"id": drink_fixture.get("id"), "quantity": choice([1, 2])}
            ]

            create_resp = await async_client.post("/purchases", json=create_payload)
            assert create_resp.status_code == 201
            created = create_resp.json()
            purchase_id = created["id"]

            old_product_qty = created["products"][0]["quantity"]
            

            new_product_qty = 3 if old_product_qty != 3 else 2

            update_payload = {
                "products": [{"id": created["products"][0]["id"], "quantity": new_product_qty}],
            }

            resp = await async_client.patch(f"/purchases/{purchase_id}", json=update_payload)
            assert resp.status_code == 200
            resp_data: dict = resp.json()

            response_data_fields = set(resp_data.keys())

            assert expected_additional_fields == response_data_fields.difference(
                set(update_payload.keys()), optional_fields
            )

            assert len(
                payload_products := sorted(update_payload["products"], key=lambda x: x["id"])
            ) == len(
                resp_products := sorted(resp_data["products"], key=lambda x: x["id"])
            )


            for idx, resp_product in enumerate(resp_products):
                assert payload_products[idx]["id"] == resp_product["id"]
                assert payload_products[idx]["quantity"] == resp_product["quantity"]


            for field in expected_additional_fields:
                assert resp_data.get(field, None) is not None

            assert resp_data["products"][0]["quantity"] == new_product_qty
