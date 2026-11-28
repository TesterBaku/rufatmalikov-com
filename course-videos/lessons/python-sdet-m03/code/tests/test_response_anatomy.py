import requests

BASE_URL = "http://localhost:3000"


def test_response_anatomy():
    response = requests.get(f"{BASE_URL}/api/products/1")

    assert response.status_code == 200          # the HTTP status
    assert response.ok                          # True for any 2xx/3xx
    assert response.headers["Content-Type"].startswith("application/json")

    product = response.json()                   # parse the JSON body into a dict/list
    assert product["name"] == "Wireless Mouse"
