import requests

BASE_URL = "http://localhost:3000"

MISSING_ID = 99999


def test_get_missing_product():
    assert requests.get(f"{BASE_URL}/api/products/{MISSING_ID}").status_code == 404


def test_update_missing_product():
    response = requests.put(
        f"{BASE_URL}/api/products/{MISSING_ID}", json={"price": 9.99}
    )
    assert response.status_code == 404


def test_delete_missing_product():
    assert requests.delete(f"{BASE_URL}/api/products/{MISSING_ID}").status_code == 404
