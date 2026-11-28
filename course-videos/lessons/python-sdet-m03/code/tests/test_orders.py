import pytest   # for pytest.approx


def test_place_order_computes_total(reset_db, base_url, api):
    payload = {
        "email": "customer@test.io",
        "items": [{"product_id": 1, "quantity": 2}],   # Wireless Mouse @ 29.99
    }
    response = api.post(f"{base_url}/api/orders", json=payload)

    assert response.status_code == 201
    order = response.json()
    # the total is computed server-side, so it's a float —
    # compare with approx (Module 1)
    assert order["total"] == pytest.approx(29.99 * 2)   # 59.98
    assert order["items"][0]["quantity"] == 2
