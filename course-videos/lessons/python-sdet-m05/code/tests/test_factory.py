def test_factory_makes_distinct_products(make_product):
    first = make_product()
    second = make_product(price=49.99)

    assert first["id"] != second["id"]
    assert second["price"] == 49.99
