import pytest
import requests

BASE_URL = "http://localhost:3000"


@pytest.mark.parametrize("category", ["electronics", "accessories", "furniture"])
def test_category_filter(category):
    response = requests.get(f"{BASE_URL}/api/products", params={"category": category})
    assert response.status_code == 200
    products = response.json()
    assert len(products) > 0
    assert all(p["category"] == category for p in products)
