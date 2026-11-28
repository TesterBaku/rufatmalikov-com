def test_product_crud_lifecycle(reset_db, base_url, api):
    # CREATE
    created = api.post(
        f"{base_url}/api/products",
        json={"name": "Lifecycle Lamp", "price": 39.99, "category": "furniture"},
    )
    assert created.status_code == 201
    product_id = created.json()["id"]

    # READ
    read = api.get(f"{base_url}/api/products/{product_id}")
    assert read.status_code == 200
    assert read.json()["name"] == "Lifecycle Lamp"

    # UPDATE
    updated = api.put(
        f"{base_url}/api/products/{product_id}", json={"price": 34.99}
    )
    assert updated.status_code == 200
    assert updated.json()["price"] == 34.99

    # DELETE
    deleted = api.delete(f"{base_url}/api/products/{product_id}")
    assert deleted.status_code == 200

    # CONFIRM GONE
    gone = api.get(f"{base_url}/api/products/{product_id}")
    assert gone.status_code == 404
