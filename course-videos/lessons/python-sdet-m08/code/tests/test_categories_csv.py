import csv
from pathlib import Path

import pytest
import requests

BASE_URL = "http://localhost:3000"


def load_rows(name):
    with open(Path(__file__).parent / "data" / name, newline="") as f:
        return list(csv.DictReader(f))


ROWS = load_rows("categories.csv")


@pytest.mark.parametrize("row", ROWS, ids=[r["category"] for r in ROWS])
def test_category_presence(row):
    products = requests.get(
        f"{BASE_URL}/api/products", params={"category": row["category"]}
    ).json()
    present = row["present"] == "true"          # CSV values are strings — convert!
    assert (len(products) > 0) is present
