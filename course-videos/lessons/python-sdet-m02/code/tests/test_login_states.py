import pytest
import requests

BASE_URL = "http://localhost:3000"


@pytest.mark.parametrize(
    "email, password, expected_status",
    [
        ("customer@test.io", "customer123", 200),   # valid login
        ("customer@test.io", "wrongpass", 401),      # bad password
        ("", "", 400),                                # missing fields
    ],
)
def test_login_states(email, password, expected_status):
    response = requests.post(
        f"{BASE_URL}/api/auth/login", json={"email": email, "password": password}
    )
    assert response.status_code == expected_status
