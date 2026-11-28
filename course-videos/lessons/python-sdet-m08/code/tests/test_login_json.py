import json
from pathlib import Path

import pytest
import requests

BASE_URL = "http://localhost:3000"
CASES = json.loads((Path(__file__).parent / "data" / "login_cases.json").read_text())


@pytest.mark.parametrize("case", CASES)
def test_login_from_json(case):
    r = requests.post(
        f"{BASE_URL}/api/auth/login",
        json={"email": case["email"], "password": case["password"]},
    )
    assert r.status_code == case["expected"]
