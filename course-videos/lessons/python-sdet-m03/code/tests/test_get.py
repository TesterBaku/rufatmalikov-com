import requests

BASE_URL = "http://localhost:3000"


def test_get_collection():
    response = requests.get(f"{BASE_URL}/api/products")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_single_resource():
    response = requests.get(f"{BASE_URL}/api/products/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_with_query_params():
    # params={...} builds ?category=electronics&search=mouse for you
    response = requests.get(
        f"{BASE_URL}/api/products",
        params={"category": "electronics", "search": "mouse"},
    )
    assert response.status_code == 200
    assert all(p["category"] == "electronics" for p in response.json())
