import pytest


@pytest.mark.parametrize(
    "category, present",
    [
        ("electronics", True),
        ("accessories", True),
        ("furniture", True),
        ("nonexistent", False),   # filter that matches nothing → empty list
    ],
)
def test_category_presence(reset_db, base_url, api, category, present):
    products = api.get(
        f"{base_url}/api/products", params={"category": category}
    ).json()
    assert (len(products) > 0) is present
    assert all(p["category"] == category for p in products)


def test_reset_restores_seed_count(reset_db, base_url, api):
    # reset_db reseeded first, so the count is the known seed total
    products = api.get(f"{base_url}/api/products").json()
    assert len(products) == 15
