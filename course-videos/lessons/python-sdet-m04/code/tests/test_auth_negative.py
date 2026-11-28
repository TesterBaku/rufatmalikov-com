import requests

BASE_URL = "http://localhost:3000"


def test_login_wrong_password():
    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json={"email": "customer@test.io", "password": "not-my-password"},
    )
    assert response.status_code == 401


def test_login_unknown_email():
    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json={"email": "ghost@test.io", "password": "whatever"},
    )
    assert response.status_code == 401
