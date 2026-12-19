
import uuid

import pytest
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.database import engine
from app.models.user import Profile, User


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


def test_email_must_be_unique_case_insensitive(db_session):
    first_user = User(
        email="Test@Example.com",
        password_hash="test-hash",
    )
    db_session.add(first_user)
    db_session.flush()

    second_user = User(
        email="test@example.com",
        password_hash="test-hash",
    )
    db_session.add(second_user)

    with pytest.raises(IntegrityError):
        db_session.flush()


def test_username_must_be_unique_case_insensitive(db_session):
    first_user = User(
        email="first@example.com",
        password_hash="test-hash",
    )
    second_user = User(
        email="second@example.com",
        password_hash="test-hash",
    )

    db_session.add_all([first_user, second_user])
    db_session.flush()

    first_profile = Profile(
        user_id=first_user.id,
        username="IdeaMaker",
    )
    second_profile = Profile(
        user_id=second_user.id,
        username="ideamaker",
    )

    db_session.add_all([first_profile, second_profile])

    with pytest.raises(IntegrityError):
        db_session.flush()


def test_profile_requires_existing_user(db_session):
    orphan_profile = Profile(
        user_id=uuid.uuid4(),
        username="orphan",
    )
    db_session.add(orphan_profile)

    with pytest.raises(IntegrityError):
        db_session.flush()


def test_deleting_user_deletes_associated_profile(db_session):
    user = User(
        email="delete@example.com",
        password_hash="test-hash",
    )
    db_session.add(user)
    db_session.flush()

    profile = Profile(
        user_id=user.id,
        username="deleteuser",
    )
    db_session.add(profile)
    db_session.flush()

    user_id = user.id

    db_session.execute(
        delete(User).where(User.id == user_id)
    )
    db_session.expire_all()

    remaining_profile = db_session.scalar(
        select(Profile).where(Profile.user_id == user_id)
    )

    assert remaining_profile is None
