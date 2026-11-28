# tests/ui/conftest.py: UI-only fixtures
import pytest


@pytest.fixture
def login_page(page, base_url):
    page.goto(f"{base_url}/auth/login")
    return page
