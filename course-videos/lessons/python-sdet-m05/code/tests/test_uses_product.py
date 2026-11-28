def test_new_product_is_listed(base_url, api, product):
    listing = api.get(f"{base_url}/api/products").json()
    assert product["id"] in [p["id"] for p in listing]
