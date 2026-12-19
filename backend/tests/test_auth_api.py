from collections.abc import Generator
from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.api import auth
from app.core.database import engine, get_db
from app.core.rate_limiter import InMemoryRateLimiter
from app.main import app
from app.models import EmailVerificationToken, Profile, User
from app.services import registration_service
from app.services.security_service import hash_verification_token


@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    connection = engine.connect()
    transaction = connection.begin()
    session = Session(
        bind=connection,
        join_transaction_mode="create_savepoint",
    )

    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def client(
    db_session: Session,
    monkeypatch: pytest.MonkeyPatch,
) -> Generator[TestClient, None, None]:
    def override_get_db() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    monkeypatch.setattr(auth, "rate_limiter", InMemoryRateLimiter())
    monkeypatch.setattr(
        registration_service,
        "send_verification_email",
        lambda recipient_email, verification_token: None,
    )

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


def create_verification_case(
    db_session: Session,
    *,
    token: str = "test-verification-token",
) -> None:
    now = datetime.now(UTC)

    user = User(
        email=f"{token[:20]}@example.com",
        password_hash="test-password-hash",
        status="pending_verification",
    )
    db_session.add(user)
    db_session.flush()

    token_record = EmailVerificationToken(
        user_id=user.id,
        token_hash=hash_verification_token(token),
        expires_at=now + timedelta(hours=24),
    )
    db_session.add(token_record)
    db_session.commit()


def test_register_success_creates_user_and_profile(
    client: TestClient,
    db_session: Session,
) -> None:
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "new@example.com",
            "password": "Correct Horse Battery Staple 42",
            "password_confirmation": "Correct Horse Battery Staple 42",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": (
            "Si l'inscription est possible, "
            "un e-mail de vérification sera envoyé."
        )
    }

    user = db_session.query(User).filter_by(
        email="new@example.com"
    ).one()

    assert user.status == "pending_verification"
    assert user.profile is not None
    assert isinstance(user.profile, Profile)


def test_register_existing_email_returns_same_public_response(
    client: TestClient,
) -> None:
    payload = {
        "email": "duplicate@example.com",
        "password": "Correct Horse Battery Staple 42",
        "password_confirmation": "Correct Horse Battery Staple 42",
    }

    first_response = client.post("/api/v1/auth/register", json=payload)
    second_response = client.post("/api/v1/auth/register", json=payload)

    assert first_response.status_code == second_response.status_code
    assert first_response.json() == second_response.json()


def test_register_rate_limit_after_five_creations(
    client: TestClient,
) -> None:
    for index in range(5):
        response = client.post(
            "/api/v1/auth/register",
            json={
                "email": f"user{index}@example.com",
                "password": "Correct Horse Battery Staple 42",
                "password_confirmation": "Correct Horse Battery Staple 42",
            },
        )
        assert response.status_code == 200

    blocked_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "sixth@example.com",
            "password": "Correct Horse Battery Staple 42",
            "password_confirmation": "Correct Horse Battery Staple 42",
        },
    )

    assert blocked_response.status_code == 429
    assert "Retry-After" in blocked_response.headers
    assert blocked_response.json()["error"]["code"] == "RATE_LIMIT_EXCEEDED"


def test_verify_email_invalid_token_returns_400(
    client: TestClient,
) -> None:
    response = client.post(
        "/api/v1/auth/verify-email",
        json={"token": "invalid-token"},
    )

    assert response.status_code == 400
    assert response.json()["error"]["code"] == "INVALID_VERIFICATION_TOKEN"


def test_verify_email_rate_limit_after_five_invalid_attempts(
    client: TestClient,
) -> None:
    for _ in range(5):
        response = client.post(
            "/api/v1/auth/verify-email",
            json={"token": "invalid-token"},
        )
        assert response.status_code == 400

    blocked_response = client.post(
        "/api/v1/auth/verify-email",
        json={"token": "invalid-token"},
    )

    assert blocked_response.status_code == 429
    assert "Retry-After" in blocked_response.headers
    assert blocked_response.json()["error"]["code"] == "RATE_LIMIT_EXCEEDED"


def test_verify_email_valid_token_succeeds(
    client: TestClient,
    db_session: Session,
) -> None:
    token = "valid-verification-token"
    create_verification_case(db_session, token=token)

    response = client.post(
        "/api/v1/auth/verify-email",
        json={"token": token},
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": "Adresse e-mail vérifiée avec succès."
    }