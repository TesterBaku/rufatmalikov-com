def test_adds_a_product(base_url, api):
    api.post(f"{base_url}/api/products", json={"name": "Extra", "price": 5})


def test_seed_has_15_products(reset_db, base_url, api):
    assert len(api.get(f"{base_url}/api/products").json()) == 15
