import pytest


def test_order_total_via_api(reset_db, base_url, api):
    # arrange: place an order straight through the API — no clicking
    api.post(
        f"{base_url}/api/orders",
        json={"email": "customer@test.io",
              "items": [{"product_id": 1, "quantity": 2}]},
    )

    # assert: the order is there with the computed total (Wireless Mouse 29.99 x 2)
    orders = api.get(f"{base_url}/api/orders").json()
    assert any(o["total"] == pytest.approx(29.99 * 2) for o in orders)
