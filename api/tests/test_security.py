from app.security import hash_password, verify_password


def test_password_hash():
    h = hash_password("secret123")
    assert verify_password("secret123", h)
    assert not verify_password("nope", h)
