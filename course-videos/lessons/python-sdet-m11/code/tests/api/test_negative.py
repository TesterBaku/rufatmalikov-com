# tests/api/test_negative.py
import pytest


@pytest.mark.api
def test_login_rejects_bad_password(base_url, api):
    r = api.post(
        f"{base_url}/api/auth/login",
        json={"email": "customer@test.io", "password": "wrong"},
    )
    assert r.status_code == 401
