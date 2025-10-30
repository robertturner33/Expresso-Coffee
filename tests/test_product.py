from http import HTTPStatus

def test_create_valid_product_returns_201_and_json(client):
    body = {
        "type": "Baked Good",
        "active": True,
        "name": "Blueberry Muffin",
        "vendor_id": 1,
        "purchasing_cost": 2.0,
        "mark_up_percentage": 50.0,
        "allergen_list": "milk, wheat"
    }

    resp = client.post("/products/", json=body)  
    assert resp.status_code == HTTPStatus.CREATED, resp.text

    data = resp.json()
    assert isinstance(data["id"], int)
    assert data["sale_price"] == 3.0

    for k in ("type", "active", "name", "vendor_id",
              "purchasing_cost", "mark_up_percentage", "allergen_list"):
        assert data[k] == body[k]

