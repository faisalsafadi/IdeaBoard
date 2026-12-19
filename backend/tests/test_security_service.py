from app.services.security_service import (
    generate_verification_token,
    hash_password,
    hash_verification_token,
    normalize_email,
    verify_password,
)


def test_normalize_email():
    assert normalize_email("  USER@Example.COM  ") == "user@example.com"


def test_hash_password_and_verify_correct_password():
    password = "MotDePasse sécurisé 2026!"
    password_hash = hash_password(password)

    assert password_hash != password
    assert verify_password(password, password_hash) is True


def test_verify_password_rejects_wrong_password():
    password_hash = hash_password("MotDePasse sécurisé 2026!")

    assert verify_password("MauvaisMotDePasse!", password_hash) is False


def test_generate_verification_token():
    token = generate_verification_token()

    assert isinstance(token, str)
    assert len(token) >= 32
    assert " " not in token


def test_hash_verification_token():
    token = "jeton-test-unique"

    token_hash = hash_verification_token(token)

    assert len(token_hash) == 64
    assert token_hash == hash_verification_token(token)
    assert token_hash != hash_verification_token("autre-jeton")
