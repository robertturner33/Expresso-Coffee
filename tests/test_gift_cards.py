from pytest import mark, fixture
from .mock_data import gift_cards


class TestGiftCard:
    class TestCreate:
        @staticmethod
        @mark.asyncio
        @mark.parametrize("valid_gift_card", gift_cards.valid_gift_cards)
        async def test_create_gift_card_returns_201_and_gift_card(
            async_client, valid_gift_card
        ):
            expected_additional_fields = {
                "active",
                "id",
                "created_at",
                "updated_at",
                "purchase_date",
            }

            resp = await async_client.post("/giftcards", json=valid_gift_card)
            resp_data: dict = resp.json()

            reponse_data_fields = set(resp_data.keys())

            assert resp.status_code == 201
            assert expected_additional_fields == reponse_data_fields.difference(
                valid_gift_card.keys()
            )

            for field in expected_additional_fields:
                assert resp_data.get(field, None) is not None

            for field in valid_gift_card.keys():
                assert valid_gift_card.get(field, None) == resp_data.get(field, None)

        @staticmethod
        @mark.asyncio
        @mark.parametrize("valid_gift_card", gift_cards.gift_cards_invalid_fields)
        async def test_create_gift_card_invalid_fields_returns_400_and_errors(
            async_client, valid_gift_card
        ):
            resp = await async_client.post("/giftcards", json=valid_gift_card)
            resp_data: dict = resp.json()

            assert resp.status_code == 400
            assert "errors" in resp_data

        @staticmethod
        @mark.asyncio
        @mark.parametrize("valid_gift_card", gift_cards.gift_cards_missing_fields)
        async def test_create_gift_card_missing_fields_returns_400_and_errors(
            async_client, valid_gift_card
        ):
            resp = await async_client.post("/giftcards", json=valid_gift_card)
            resp_data: dict = resp.json()

            assert resp.status_code == 400
            assert "errors" in resp_data

        @staticmethod
        @mark.asyncio
        @mark.parametrize(
            "extra_fields", [{"extra_field_1": "value1"}, {"extra_field_2": 12345}]
        )
        async def test_create_gift_card_extra_fields_returns_400_and_errors(
            async_client, extra_fields
        ):
            base_payload = gift_cards.valid_gift_cards[0]
            payload = {**base_payload, **extra_fields}
            resp = await async_client.post("/giftcards", json=payload)
            resp_data: dict = resp.json()

            assert resp.status_code == 400
            assert "errors" in resp_data

    class TestUpdate:
        @fixture(scope="function")
        async def created_gift_card(self, async_client):
            payload = gift_cards.valid_gift_cards[0]
            resp = await async_client.post("/giftcards", json=payload)
            return resp.json()

        @staticmethod
        @mark.asyncio
        @mark.parametrize(
            "update_data",
            [
                {"remaining_balance": 30.00},
                {"code": "UPDA-TEDY-CODE-1234"},
                {"initial_balance": 150.00, "remaining_balance": 150.00},
            ],
        )
        async def test_update_gift_card_returns_200_and_updated_gift_card(
            async_client, created_gift_card, update_data
        ):
            gift_card_id = created_gift_card["id"]
            resp = await async_client.patch(
                f"/giftcards/{gift_card_id}", json=update_data
            )
            resp_data: dict = resp.json()

            assert resp.status_code == 200

            for field in update_data.keys():
                assert update_data.get(field, None) == resp_data.get(field, None)

        @staticmethod
        @mark.asyncio
        async def test_update_gift_card_to_zero_balance_deactivates_card(
            async_client, created_gift_card
        ):
            gift_card_id = created_gift_card["id"]
            update_data = {"remaining_balance": 0.00}
            resp = await async_client.patch(
                f"/giftcards/{gift_card_id}", json=update_data
            )
            resp_data: dict = resp.json()

            assert resp.status_code == 200
            assert resp_data.get("remaining_balance", None) == 0.00
            assert resp_data.get("active", None) is False

    class TestRead:
        @staticmethod
        @fixture(scope="class")
        async def gift_card_fixture(async_client):
            gift_card_payload = gift_cards.valid_gift_cards[0]
            resp = await async_client.post("/giftcards", json=gift_card_payload)
            yield resp.json()

        @staticmethod
        @mark.asyncio
        async def test_get_gift_card_by_id_returns_200_and_gift_card(
            async_client, gift_card_fixture
        ):
            """Test retrieving a gift card by numeric ID using /{id} path parameter."""
            resp = await async_client.get(f"/giftcards/{gift_card_fixture['id']}")
            assert resp.status_code == 200
            assert resp.json() == gift_card_fixture

        @staticmethod
        @mark.asyncio
        async def test_get_gift_card_by_code_returns_200_and_gift_card(
            async_client, gift_card_fixture
        ):
            """Test retrieving a gift card by code using ?code= query parameter."""
            resp = await async_client.get(
                f"/giftcards/?code={gift_card_fixture['code']}"
            )
            assert resp.status_code == 200
            assert resp.json() == gift_card_fixture

        @staticmethod
        @mark.asyncio
        async def test_get_gift_card_not_found_by_id_returns_404(async_client):
            """Test that requesting a non-existent gift card ID returns 404."""
            resp = await async_client.get("/giftcards/999999")
            assert resp.status_code == 404

        @staticmethod
        @mark.asyncio
        async def test_get_gift_card_not_found_by_code_returns_404(async_client):
            """Test that requesting a non-existent gift card code returns 404."""
            resp = await async_client.get("/giftcards/?code=NONEXISTENT-CODE-1234")
            assert resp.status_code == 404

        @staticmethod
        @mark.asyncio
        async def test_get_gift_card_without_code_returns_422(async_client):
            """Test that requesting /giftcards/ without code parameter returns 422."""
            resp = await async_client.get("/giftcards/")
            assert resp.status_code == 422
            resp_data = resp.json()
            # Check if response is either a string or has a detail field
            if isinstance(resp_data, str):
                assert "code or id must be entered" in resp_data.lower()
            else:
                assert "detail" in resp_data
                assert "code or id must be entered" in resp_data["detail"].lower()
