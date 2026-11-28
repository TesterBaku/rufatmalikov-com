# tests/test_pg_order.py — the same order check against Postgres
import os

import psycopg
import pytest

# Credentials come from the environment, never hard-coded.
# e.g. postgresql://testuser:testpass@localhost:5432/testmarket
DSN = os.environ["DATABASE_URL"]


def test_order_row_in_postgres():
    order_id = 1
    with psycopg.connect(DSN) as con:
        with con.cursor() as cur:
            cur.execute(
                "SELECT status, total FROM orders WHERE id = %s",  # %s, not ?
                (order_id,),
            )
            row = cur.fetchone()

    assert row[0] == "pending"
    assert float(row[1]) == pytest.approx(59.98)  # NUMERIC comes back as Decimal
