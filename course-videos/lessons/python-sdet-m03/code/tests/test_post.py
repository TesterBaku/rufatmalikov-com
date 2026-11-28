# api, base_url, reset_db come from Module 2's conftest.py
def test_create_product(reset_db, base_url, api):
    payload = {"name": "Test Widget", "price": 9.99, "category": "electronics"}
    response = api.post(f"{base_url}/api/products", json=payload)

    assert response.status_code == 201          # Created
    body = response.json()
    assert body["id"]                           # server assigned an id
    assert body["name"] == "Test Widget"        # echoes what we sent
    assert body["price"] == 9.99
