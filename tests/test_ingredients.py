
import pytest


    resp = await async_client.post("/ingredients", json=body)
    data = resp.json()
    data.pop("id") 
    assert data == body # the variable "data" is not defined.
    assert resp.status_code == HTTPStatus.CREATED, resp.text
