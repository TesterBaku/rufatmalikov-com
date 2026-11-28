import requests

BASE_URL = "http://localhost:3000"


def test_response_content_type():
    response = requests.get(f"{BASE_URL}/api/products")
    assert response.headers["Content-Type"].startswith("application/json")


def test_send_request_headers():
    # custom headers go in headers={...}; json= already sets Content-Type
    response = requests.get(
        f"{BASE_URL}/api/products",
        headers={"Accept": "application/json"},
    )
    assert response.status_code == 200
