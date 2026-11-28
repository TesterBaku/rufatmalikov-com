# tests/test_db_order.py
import pytest


def test_order_persists_to_the_database(reset_db, base_url, api, db):
    # act: place an order through the API
    r = api.post(
        f"{base_url}/api/orders",
        json={
            "email": "customer@test.io",
            "items": [{"product_id": 1, "quantity": 2}],
        },
    )
    assert r.status_code == 201
    order_id = r.json()["id"]

    # assert: the order row was persisted with the right status and total
    order = db.execute(
        "SELECT status, total FROM orders WHERE id = ?", (order_id,)
    ).fetchone()
    assert order is not None  # the row exists at all — it saved
    assert order["status"] == "pending"
    assert order["total"] == pytest.approx(59.98)  # Wireless Mouse 29.99 x 2

    # assert: the line items were persisted (JOIN orders -> order_items)
    items = db.execute(
        """SELECT oi.product_id, oi.quantity
           FROM orders o
           JOIN order_items oi ON oi.order_id = o.id
           WHERE o.id = ?""",
        (order_id,),
    ).fetchall()
    assert [(i["product_id"], i["quantity"]) for i in items] == [(1, 2)]
