import requests
from playwright.sync_api import expect


def test_products_page_shows_the_seed(page, base_url):
    requests.post(f"{base_url}/api/reset")    # arrange: known 15-product state (API)

    page.goto(f"{base_url}/products")         # verify: the UI renders them
    expect(page.get_by_test_id("product-card")).to_have_count(15)
