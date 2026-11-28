import requests

BASE_URL = "http://localhost:3000"


def test_error_body_is_helpful():
    response = requests.post(f"{BASE_URL}/api/auth/login", json={})
    assert response.status_code == 400

    body = response.json()
    assert "error" in body                       # the API returns an error field
    assert "required" in body["error"].lower()   # …and it says what's wrong
