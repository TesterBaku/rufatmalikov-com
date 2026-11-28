# tests/conftest.py
import sqlite3
from pathlib import Path

import pytest
import requests

# Point this at your TestMarket Lab clone's database file.
DB_PATH = Path("/home/user/testmarket-lab/data/testmarket.db")


@pytest.fixture(scope="session")
def base_url():
    return "http://localhost:3000"


@pytest.fixture
def api(base_url):
    session = requests.Session()
    yield session
    session.close()


@pytest.fixture
def reset_db(base_url):
    requests.post(f"{base_url}/api/reset")
    yield


@pytest.fixture
def db():
    con = sqlite3.connect(f"file:{DB_PATH.as_posix()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    yield con
    con.close()
