import pytest


def test_order_uses_the_made_product(base_url, api, make_product):
    widget = make_product(price=25.00)                      # arrange: a $25 product

    api.post(                                               # arrange: order 2 of them
        f"{base_url}/api/orders",
        json={"email": "customer@test.io",
              "items": [{"product_id": widget["id"], "quantity": 2}]},
    )

    orders = api.get(f"{base_url}/api/orders").json()        # assert: total is right
    assert any(o["total"] == pytest.approx(50.00) for o in orders)
