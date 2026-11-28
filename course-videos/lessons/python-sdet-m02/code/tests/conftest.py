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
    """Reseed TestMarket Lab before the test, so it starts from a known state."""
    requests.post(f"{base_url}/api/reset")
    yield
    # No teardown needed: reseeding *before* each test is enough — the next test
    # that wants a clean slate just requests reset_db and reseeds itself. Adding a
    # second reset here would only double the work.
