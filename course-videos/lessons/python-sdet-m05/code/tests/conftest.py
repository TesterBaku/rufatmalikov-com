import pytest
import requests


@pytest.fixture(scope="session")
def base_url():
    return "http://localhost:3000"


@pytest.fixture
def api(base_url):
    session = requests.Session()
    yield session
    session.close()


@pytest.fixture
def reset_db(base_url):
    requests.post(f"{base_url}/api/reset")
    yield


@pytest.fixture
def product(reset_db, base_url, api):
    """Make a fresh product and give the test its data."""
    created = api.post(
        f"{base_url}/api/products",
        json={"name": "Fixture Product", "price": 19.99, "category": "electronics"},
    )
    return created.json()


@pytest.fixture
def make_product(reset_db, base_url, api):
    """Return a factory that makes products with unique names."""
    count = 0

    def _make(**overrides):
        nonlocal count
        count += 1
        payload = {
            "name": f"Widget {count}",           # unique per call
            "price": 9.99,
            "category": "electronics",
        }
        payload.update(overrides)                # let callers override any field
        return api.post(f"{base_url}/api/products", json=payload).json()

    return _make
