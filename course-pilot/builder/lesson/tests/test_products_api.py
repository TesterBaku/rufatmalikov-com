import requests

BASE_URL = "http://localhost:3000"


def test_products_returns_a_nonempty_list():
    response = requests.get(f"{BASE_URL}/api/products")
    assert response.status_code == 200
    products = response.json()
    assert isinstance(products, list)
    assert len(products) > 0


def test_each_product_has_core_fields():
    products = requests.get(f"{BASE_URL}/api/products").json()
    assert products
    for product in products:
        assert "id" in product
        assert "name" in product
        assert "price" in product


def test_category_filter_returns_only_that_category():
    response = requests.get(
        f"{BASE_URL}/api/products", params={"category": "electronics"}
    )
    assert response.status_code == 200
    products = response.json()
    assert len(products) > 0
    assert all(p["category"] == "electronics" for p in products)
