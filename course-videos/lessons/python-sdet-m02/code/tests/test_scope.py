import pytest
import requests


@pytest.fixture(scope="session")
def base_url():
    # built once for the entire test run
    return "http://localhost:3000"


@pytest.fixture(scope="module")
def all_products(base_url):
    # fetched once per test file, reused by every test in it
    return requests.get(f"{base_url}/api/products").json()


def test_has_products(all_products):
    assert len(all_products) > 0


def test_products_have_names(all_products):
    assert all("name" in p for p in all_products)
