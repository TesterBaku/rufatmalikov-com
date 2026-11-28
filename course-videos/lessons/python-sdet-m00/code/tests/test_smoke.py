import requests

BASE_URL = "http://localhost:3000"


def test_products_endpoint_is_up():
    response = requests.get(f"{BASE_URL}/api/products")

    # The request succeeded
    assert response.status_code == 200

    # The body is a JSON array with products in it
    products = response.json()
    assert isinstance(products, list)
    assert len(products) > 0
