def test_a(page, base_url):
    page.goto(f"{base_url}/auth/login")
    page.get_by_label("Email").fill("customer@test.io")
    page.get_by_label("Password").fill("customer123")
    page.get_by_test_id("login-submit").click()
    # ...

def test_b(page, base_url):
    page.goto(f"{base_url}/auth/login")               # same four lines again
    page.get_by_label("Email").fill("customer@test.io")
    page.get_by_label("Password").fill("customer123")
    page.get_by_test_id("login-submit").click()
    # ...
