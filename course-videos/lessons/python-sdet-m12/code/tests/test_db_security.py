# tests/test_db_security.py
def test_password_is_stored_hashed(db):
    row = db.execute(
        "SELECT password FROM users WHERE email = ?", ("customer@test.io",)
    ).fetchone()
    stored = row["password"]

    assert stored != "customer123"      # never the plain-text password
    assert stored.startswith("$2")      # a bcrypt hash
    assert len(stored) == 60            # bcrypt hashes are 60 chars
