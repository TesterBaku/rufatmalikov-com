# tests/api/test_products.py
import pytest


@pytest.mark.smoke
@pytest.mark.api
def test_products_endpoint_up(api, products_url):
    r = api.get(products_url)
    assert r.status_code == 200


@pytest.mark.smoke
@pytest.mark.api
def test_get_single_product(api, products_url):
    r = api.get(f"{products_url}/1")
    assert r.status_code == 200
    assert r.json()["name"] == "Wireless Mouse"


@pytest.mark.api
def test_category_filter(api, products_url):
    r = api.get(products_url, params={"category": "electronics"})
    assert all(p["category"] == "electronics" for p in r.json())


@pytest.mark.api
@pytest.mark.skip(reason="demo: a skipped test shows up in the -ra summary")
def test_search_by_name(api, products_url):
    ...
