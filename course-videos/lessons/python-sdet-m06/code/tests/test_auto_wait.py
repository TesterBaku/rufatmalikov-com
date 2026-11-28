import requests
from playwright.sync_api import expect


def test_search_filters_the_list(page, base_url):
    requests.post(f"{base_url}/api/reset")    # known seed: deterministic count
    page.goto(f"{base_url}/products")
    page.get_by_test_id("search-input").fill("keyboard")
    page.get_by_test_id("apply-filters").click()

    # no sleep — expect retries until the filtered list has settled
    expect(page.get_by_test_id("product-card")).to_have_count(1)
    expect(page.get_by_text("Mechanical Keyboard")).to_be_visible()
