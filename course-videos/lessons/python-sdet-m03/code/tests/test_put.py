def test_update_product(reset_db, base_url, api):
    # make one to update
    created = api.post(
        f"{base_url}/api/products",
        json={"name": "Old Name", "price": 5.00, "category": "accessories"},
    ).json()
    product_id = created["id"]

    # update it
    response = api.put(
        f"{base_url}/api/products/{product_id}",
        json={"name": "New Name", "price": 7.50},
    )

    assert response.status_code == 200
    updated = response.json()
    assert updated["name"] == "New Name"
    assert updated["price"] == 7.50
