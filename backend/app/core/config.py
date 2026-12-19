
import os

from dotenv import load_dotenv

load_dotenv()


def get_database_url() -> str:
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError(
            "La variable DATABASE_URL est absente de la configuration."
        )

    return database_url


def get_smtp_host() -> str:
    return os.getenv("SMTP_HOST", "127.0.0.1")


def get_smtp_port() -> int:
    try:
        port = int(os.getenv("SMTP_PORT", "1025"))
    except ValueError as exc:
        raise RuntimeError("La variable SMTP_PORT doit être un entier.") from exc

    if not 1 <= port <= 65535:
        raise RuntimeError("La variable SMTP_PORT est invalide.")

    return port


def get_smtp_from_email() -> str:
    return os.getenv("SMTP_FROM_EMAIL", "no-reply@ideaboard.local")


def get_email_verification_expire_hours() -> int:
    try:
        hours = int(os.getenv("EMAIL_VERIFICATION_EXPIRE_HOURS", "24"))
    except ValueError as exc:
        raise RuntimeError(
            "La durée de validité des emails doit être un entier."
        ) from exc

    if hours <= 0:
        raise RuntimeError("La durée de validité des emails doit être positive.")

    return hours


def get_frontend_origin() -> str:
    origin = os.getenv("FRONTEND_ORIGIN", "").rstrip("/")

    if not origin:
        raise RuntimeError(
            "La variable FRONTEND_ORIGIN est absente de la configuration."
        )

    return origin
