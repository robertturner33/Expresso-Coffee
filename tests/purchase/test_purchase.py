from __future__ import annotations
from http import HTTPStatus

def test_create_valid_purchase_returns_201_and_json(client):
    body = {
        "customer_id": 1,
        "promo_code_id": None,
        "purchase_total": 27.0,
        "products": [{"product_id": 1, "quantity": 2}],
        "payment_method": "cash",
    }

    resp = client.post("/purchases/", json=body)
    assert resp.status_code == HTTPStatus.CREATED, resp.text

    data = resp.json()
    assert isinstance(data["id"], int)
    assert isinstance(data["purchase_date"], str) and len(data["purchase_date"]) > 0

    # echo checks
    assert data["customer_id"] == body["customer_id"]
    assert data["promo_code_id"] == body["promo_code_id"]
    assert data["purchase_total"] == body["purchase_total"]
    assert data["payment_method"] == body["payment_method"]
    assert data["products"] == body["products"]
