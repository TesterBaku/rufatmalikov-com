# tests/api/test_login_matrix.py
import json
from pathlib import Path

import pytest

DATA = Path(__file__).parent.parent / "data" / "login_cases.json"
CASES = json.loads(DATA.read_text())


@pytest.mark.api
@pytest.mark.parametrize(
    "case", CASES, ids=[f"{c['email']}->{c['expected']}" for c in CASES]
)
def test_login_matrix(case, base_url, api):
    r = api.post(
        f"{base_url}/api/auth/login",
        json={"email": case["email"], "password": case["password"]},
    )
    assert r.status_code == case["expected"]
