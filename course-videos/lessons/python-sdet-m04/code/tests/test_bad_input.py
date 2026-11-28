import requests

BASE_URL = "http://localhost:3000"


def test_login_missing_password():
    response = requests.post(
        f"{BASE_URL}/api/auth/login", json={"email": "customer@test.io"}
    )
    assert response.status_code == 400


def test_create_product_missing_price():
    response = requests.post(f"{BASE_URL}/api/products", json={"name": "No Price"})
    assert response.status_code == 400


def test_register_password_too_short():
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json={"name": "Sam", "email": "sam@test.io", "password": "x"},   # < 6 chars
    )
    assert response.status_code == 400
