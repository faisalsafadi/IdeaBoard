import logging
import smtplib
from datetime import UTC, datetime, timedelta

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import get_email_verification_expire_hours
from app.models import User
from app.models.enums import UserStatus
from app.repositories.user_repository import (
    consume_email_verification_token,
    create_email_verification_token,
    create_user,
    get_user_by_email,
)
from app.services.email_service import send_verification_email
from app.services.security_service import (
    generate_verification_token,
    hash_password,
    hash_verification_token,
    normalize_email,
)

logger = logging.getLogger(__name__)


class EmailAlreadyRegisteredError(Exception):
    """Raised when an email address is already registered."""


def register_user(
    db: Session,
    email: str,
    password: str,
) -> None:
    normalized_email = normalize_email(email)

    existing_user = get_user_by_email(db, normalized_email)

    if existing_user is not None:
        raise EmailAlreadyRegisteredError

    verification_token = generate_verification_token()
    token_hash = hash_verification_token(verification_token)

    now = datetime.now(UTC)
    expires_at = now + timedelta(
        hours=get_email_verification_expire_hours()
    )

    try:
        user = create_user(
            db=db,
            email=normalized_email,
            password_hash=hash_password(password),
        )

        create_email_verification_token(
            db=db,
            user_id=user.id,
            token_hash=token_hash,
            expires_at=expires_at,
        )

        db.commit()

    except IntegrityError as exc:
        db.rollback()
        raise EmailAlreadyRegisteredError from exc

    except Exception:
        db.rollback()
        raise

    try:
        send_verification_email(
            recipient_email=normalized_email,
            verification_token=verification_token,
        )
    except (OSError, smtplib.SMTPException):
        logger.warning(
            "Le compte est enregistré, mais l'e-mail de vérification "
            "n'a pas pu être envoyé."
        )

class InvalidVerificationTokenError(Exception):
    """Raised when an email verification token is invalid."""


def verify_user_email(
    db: Session,
    token: str,
) -> None:
    token_hash = hash_verification_token(token)
    now = datetime.now(UTC)

    try:
        verification_token = consume_email_verification_token(
            db=db,
            token_hash=token_hash,
            now=now,
        )

        if verification_token is None:
            raise InvalidVerificationTokenError

        user = db.get(User, verification_token.user_id)

        if user is None or user.status != UserStatus.PENDING_VERIFICATION.value:
            raise InvalidVerificationTokenError

        user.status = UserStatus.ACTIVE.value
        user.email_verified_at = now

        db.commit()

    except InvalidVerificationTokenError:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise