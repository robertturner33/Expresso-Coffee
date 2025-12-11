import pytest
from .mock_data import vendors

class TestVendors:
    class TestCreate:
        @staticmethod
        @pytest.mark.asyncio
        async def test_create_vendor(async_client):
            payload = {
                "company_name": "American Bakery",
                "addresses": [
                    {
                        "street": "123 Main St",
                        "city": "Springfield",
                        "state": "IL",
                        "zip": "62701",
                    }
                ],
                "contacts": [
                    {
                        "name": "Michael Scott",
                        "email": "michaelscott@dundermifflin.com",
                        "title": "Manager",
                        "phone_number": "1234567890",
                    }
                ],
            }
            resp = await async_client.post("/vendors", json=payload)
            assert resp.status_code == 201
            body = resp.json()
            assert body["company_name"] == payload["company_name"]

            for expected, actual in zip(payload["addresses"], body["addresses"]):
                for key in expected:
                    assert actual[key] == expected[key]

            for expected, actual in zip(payload["contacts"], body["contacts"]):
                for key in expected:
                    assert actual[key] == expected[key]


        @staticmethod
        @pytest.mark.asyncio
        async def test_create_vendor_too_many_contacts(async_client):
            payload = {
                "company_name": "Bakery Inc",
                "addresses": [
                    {
                        "street": "456 First Ave",
                        "city": "Silicon Valley",
                        "state": "CA",
                        "zip": "94043",
                    }
                ],
                "contacts": [
                    {
                        "name": "Alice Johnson",
                        "email": "alicej@mail.com",
                        "title": "supervisor",
                        "phone_number": "1112223333",
                    },
                    {
                        "name": "Bob Smith",
                        "email": "bobs@mail.com",
                        "title": "manager",
                        "phone_number": "4445556666",
                    },
                    {
                        "name": "Charlie Brown",
                        "email": "charlieb@mail.com",
                        "title": "baker",
                        "phone_number": "7778889999",
                    },
                    {
                        "name": "Diana Prince",
                        "email": "dianap@mail.com",
                        "title": "ceo",
                        "phone_number": "0001112222",
                    },
                ],
            }
            resp = await async_client.post("/vendors", json=payload)
            assert resp.status_code == 400
            body = resp.json()
            assert "errors" in body


    class TestGet:
        @pytest.fixture(scope="class", autouse=True)
        async def vendor_fixture(self, async_client):
            payload = vendors.valid_vendors[0]
            resp = await async_client.post("/vendors", json=payload)
            yield resp.json()

        @staticmethod
        @pytest.mark.asyncio
        async def test_get_vendor_by_name(async_client, vendor_fixture):

            resp = await async_client.get(f"/vendors/{vendor_fixture['company_name']}")
            resp_data = resp.json()
            assert resp.status_code == 200
            assert resp_data == vendor_fixture

        @staticmethod
        @pytest.mark.asyncio
        async def test_get_vendor_by_name_not_found(async_client):
            get_resp = await async_client.get("/vendors/NonexistentVendor")
            assert get_resp.status_code == 404
            body = get_resp.json()
            assert "errors" in body


    class TestUpdate:
        @pytest.fixture(scope="class", autouse=True)
        async def vendor_fixture(self, async_client):
            payload = vendors.valid_vendors[1]
            resp = await async_client.post("/vendors", json=payload)
            yield resp.json()

        @staticmethod
        @pytest.mark.asyncio
        @pytest.mark.parametrize("update_payload", vendors.update_payloads[0])
        async def test_update_vendor(async_client, vendor_fixture, update_payload):
            test_vendor_id = vendor_fixture["id"]
            updated_key = list(update_payload.keys())[0]
            resp = await async_client.patch(f"/vendors/{test_vendor_id}", json=update_payload)
            resp_data = resp.json()
            assert resp.status_code == 200
            if isinstance(val := update_payload[updated_key], list):
                assert len(resp_data[updated_key]) == len(vendor_fixture[updated_key]) + len(val)
            else:
                assert resp_data[updated_key] == update_payload[updated_key]

        @staticmethod
        @pytest.mark.asyncio
        async def test_update_vendor_name(async_client, vendor_fixture):
            test_vendor_id = vendor_fixture["id"]
            new_name = "Updated Vendor Name"
            expected_response = {**vendor_fixture, "company_name": new_name}
            resp = await async_client.patch(f"/vendors/{test_vendor_id}", json={'company_name': new_name})
            resp_data = resp.json()
            assert resp.status_code == 200
            assert resp_data['company_name'] == new_name

