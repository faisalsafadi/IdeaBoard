from datetime import UTC, datetime, timedelta
from unittest.mock import Mock

import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import engine
from app.models import EmailVerificationToken, Profile, User
from app.services import registration_service
from app.services.registration_service import (
    EmailAlreadyRegisteredError,
    InvalidVerificationTokenError,
    register_user,
    verify_user_email,
)
from app.services.security_service import (
    hash_verification_token,
    verify_password,
)


@pytest.fixture
def db_session():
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


def test_register_user_creates_user_and_profile(
    db_session,
    monkeypatch,
):
    sent_emails = []

    def fake_send_verification_email(
        recipient_email,
        verification_token,
    ):
        sent_emails.append((recipient_email, verification_token))

    monkeypatch.setattr(
        registration_service,
        "send_verification_email",
        fake_send_verification_email,
    )

    register_user(
        db=db_session,
        email="  Test@Example.com  ",
        password="correct horse battery staple",
    )

    user = db_session.scalar(
        select(User).where(User.email == "test@example.com")
    )

    assert user is not None
    assert user.status == "pending_verification"
    assert user.email_verified_at is None
    assert user.profile is not None
    assert user.profile.username is None
    assert verify_password(
        "correct horse battery staple",
        user.password_hash,
    )
    assert user.password_hash != "correct horse battery staple"
    assert len(sent_emails) == 1
    assert sent_emails[0][0] == "test@example.com"


def test_register_user_stores_only_token_hash(
    db_session,
    monkeypatch,
):
    sent_emails = []

    def fake_send_verification_email(
        recipient_email,
        verification_token,
    ):
        sent_emails.append(verification_token)

    monkeypatch.setattr(
        registration_service,
        "send_verification_email",
        fake_send_verification_email,
    )

    register_user(
        db=db_session,
        email="token@example.com",
        password="correct horse battery staple",
    )

    token_record = db_session.scalar(
        select(EmailVerificationToken)
    )

    assert token_record is not None
    assert len(sent_emails) == 1
    assert token_record.token_hash == hash_verification_token(
        sent_emails[0]
    )
    assert token_record.token_hash != sent_emails[0]


def test_register_user_sets_token_expiration(
    db_session,
    monkeypatch,
):
    monkeypatch.setattr(
        registration_service,
        "send_verification_email",
        Mock(),
    )

    before = datetime.now(UTC)

    register_user(
        db=db_session,
        email="expiration@example.com",
        password="correct horse battery staple",
    )

    after = datetime.now(UTC)

    token_record = db_session.scalar(
        select(EmailVerificationToken)
    )

    assert token_record is not None

    expected_minimum = before + timedelta(hours=24)
    expected_maximum = after + timedelta(hours=24)

    assert expected_minimum <= token_record.expires_at
    assert token_record.expires_at <= expected_maximum


def test_register_user_rejects_existing_email(
    db_session,
    monkeypatch,
):
    monkeypatch.setattr(
        registration_service,
        "send_verification_email",
        Mock(),
    )

    register_user(
        db=db_session,
        email="existing@example.com",
        password="correct horse battery staple",
    )

    with pytest.raises(EmailAlreadyRegisteredError):
        register_user(
            db=db_session,
            email="EXISTING@example.com",
            password="another correct password",
        )


def test_register_user_keeps_account_when_smtp_fails(
    db_session,
    monkeypatch,
):
    def fail_sending_email(**kwargs):
        raise OSError("SMTP unavailable")

    monkeypatch.setattr(
        registration_service,
        "send_verification_email",
        fail_sending_email,
    )

    register_user(
        db=db_session,
        email="smtp@example.com",
        password="correct horse battery staple",
    )

    user = db_session.scalar(
        select(User).where(User.email == "smtp@example.com")
    )

    assert user is not None
    assert user.status == "pending_verification"

    token_record = db_session.scalar(
        select(EmailVerificationToken).where(
            EmailVerificationToken.user_id == user.id
        )
    )

    assert token_record is not None

    profile = db_session.scalar(
        select(Profile).where(Profile.user_id == user.id)
    )

    assert profile is not None

def create_verification_case(
    db_session,
    *,
    token="test-verification-token",
    status="pending_verification",
    expires_at=None,
    used_at=None,
):
    now = datetime.now(UTC)

    user = User(
        email=f"{token[:20]}@example.com",
        password_hash="test-password-hash",
        status=status,
    )
    db_session.add(user)
    db_session.flush()

    token_record = EmailVerificationToken(
        user_id=user.id,
        token_hash=hash_verification_token(token),
        expires_at=expires_at or now + timedelta(hours=24),
        used_at=used_at,
    )
    db_session.add(token_record)
    db_session.flush()
    db_session.commit()

    return user, token_record, token


def test_verify_user_email_activates_account(db_session):
    user, token_record, token = create_verification_case(db_session)

    verify_user_email(db_session, token)

    db_session.refresh(user)
    db_session.refresh(token_record)

    assert user.status == "active"
    assert user.email_verified_at is not None
    assert token_record.used_at is not None


def test_verify_user_email_rejects_expired_token(db_session):
    user, token_record, token = create_verification_case(
        db_session,
        expires_at=datetime.now(UTC) - timedelta(hours=1),
    )
    user_id = user.id
    token_id = token_record.id

    with pytest.raises(InvalidVerificationTokenError):
        verify_user_email(db_session, token)

    user = db_session.get(User, user_id)
    token_record = db_session.get(EmailVerificationToken, token_id)

    assert user.status == "pending_verification"
    assert user.email_verified_at is None
    assert token_record.used_at is None


def test_verify_user_email_rejects_used_token(db_session):
    previous_use = datetime.now(UTC) - timedelta(minutes=5)

    user, token_record, token = create_verification_case(
        db_session,
        used_at=previous_use,
    )
    user_id = user.id
    token_id = token_record.id

    with pytest.raises(InvalidVerificationTokenError):
        verify_user_email(db_session, token)

    user = db_session.get(User, user_id)
    token_record = db_session.get(EmailVerificationToken, token_id)

    assert user.status == "pending_verification"
    assert token_record.used_at is not None


def test_verify_user_email_rejects_unknown_token(db_session):
    with pytest.raises(InvalidVerificationTokenError):
        verify_user_email(db_session, "unknown-verification-token")


def test_verify_user_email_rejects_suspended_account(db_session):
    user, token_record, token = create_verification_case(
        db_session,
        status="suspended",
    )
    user_id = user.id
    token_id = token_record.id

    with pytest.raises(InvalidVerificationTokenError):
        verify_user_email(db_session, token)

    user = db_session.get(User, user_id)
    token_record = db_session.get(EmailVerificationToken, token_id)

    assert user.status == "suspended"
    assert user.email_verified_at is None

    # Le rollback doit également annuler la consommation du jeton.
    assert token_record.used_at is None


def test_verify_user_email_rolls_back_after_commit_failure(
    db_session,
    monkeypatch,
):
    user, token_record, token = create_verification_case(db_session)

    def fail_commit():
        raise RuntimeError("Simulated database failure")

    monkeypatch.setattr(db_session, "commit", fail_commit)

    with pytest.raises(RuntimeError, match="Simulated database failure"):
        verify_user_email(db_session, token)

    user = db_session.get(User, user.id)
    token_record = db_session.get(
        EmailVerificationToken,
        token_record.id,
    )

    assert user.status == "pending_verification"
    assert user.email_verified_at is None
    assert token_record.used_at is None