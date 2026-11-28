import pytest
import requests

BASE_URL = "http://localhost:3000"


@pytest.mark.parametrize(
    "payload, expected_status",
    [
        ({"email": "customer@test.io", "password": "customer123"}, 200),  # control
        ({"email": "customer@test.io", "password": "wrong"}, 401),  # bad password
        ({"email": "ghost@test.io", "password": "whatever"}, 401),  # unknown email
        ({"email": "customer@test.io"}, 400),  # missing password
        ({}, 400),  # missing everything
    ],
    ids=["valid", "bad-password", "unknown-email", "missing-password", "empty"],
)
def test_login_validation(payload, expected_status):
    response = requests.post(f"{BASE_URL}/api/auth/login", json=payload)
    assert response.status_code == expected_status
