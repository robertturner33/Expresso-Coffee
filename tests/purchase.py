from http import HTTPStatus

# def test_create_purchase_integration(client):
#     """
#     Basic integration test for POST /purchase endpoint.
#     Just confirms that a 201 Created (or 200 OK) is returned.
#     """
#     payload = {
#         "customer_id": 1,
#         "promo_code_id": None,
#         "products": [
#             {"product_id": 1, "quantity": 2, "unit_price": 7.25},
#             {"product_id": 2, "quantity": 1, "unit_price": 12.50}
#         ],
#         "payment_type": "credit_card"
#     }

#     response = client.post("/purchase", json=payload)

#     assert response.status_code in (HTTPStatus.CREATED, HTTPStatus.OK), response.text
