# tests/api/test_orders.py
import pytest


@pytest.mark.api
@pytest.mark.smoke
def test_order_total(reset_db, base_url, api):
    r = api.post(
        f"{base_url}/api/orders",
        json={
            "email": "customer@test.io",
            "items": [{"product_id": 1, "quantity": 2}],
        },
    )
    assert r.status_code == 201
    assert r.json()["total"] == pytest.approx(29.99 * 2)
