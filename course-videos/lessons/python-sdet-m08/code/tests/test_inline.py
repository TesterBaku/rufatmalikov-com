import pytest
import requests

BASE_URL = "http://localhost:3000"


@pytest.mark.parametrize(
    "email, password, expected",
    [
        ("customer@test.io", "customer123", 200),
        ("customer@test.io", "wrong", 401),
        ("", "", 400),
    ],
)
def test_login(email, password, expected):
    r = requests.post(
        f"{BASE_URL}/api/auth/login", json={"email": email, "password": password}
    )
    assert r.status_code == expected
