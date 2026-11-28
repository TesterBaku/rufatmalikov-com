import pytest
import requests

BASE_URL = "http://localhost:3000"


@pytest.fixture
def api():
    # setup: a Session reuses the TCP connection across requests
    session = requests.Session()
    yield session          # the test runs here
    # teardown: always runs, even if the test raised
    session.close()


def test_products_with_session(api):
    response = api.get(f"{BASE_URL}/api/products")
    assert response.status_code == 200
