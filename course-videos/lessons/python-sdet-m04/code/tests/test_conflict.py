import requests

BASE_URL = "http://localhost:3000"


def test_register_duplicate_email():
    # customer@test.io is a seeded account, so registering it again conflicts
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json={
            "name": "Impostor", "email": "customer@test.io", "password": "secret123"
        },
    )
    assert response.status_code == 409
