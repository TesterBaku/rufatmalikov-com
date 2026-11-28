def test_clean_db_has_seed_products(reset_db, base_url, api):
    products = api.get(f"{base_url}/api/products").json()
    assert len(products) == 15   # the seed always has 15 products
