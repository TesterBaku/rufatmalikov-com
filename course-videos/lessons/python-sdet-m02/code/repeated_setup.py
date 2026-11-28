import requests

BASE_URL = "http://localhost:3000"

def test_products():
    products = requests.get(f"{BASE_URL}/api/products").json()
    assert len(products) > 0

def test_electronics():
    products = requests.get(
        f"{BASE_URL}/api/products", params={"category": "electronics"}
    ).json()
    assert len(products) > 0
