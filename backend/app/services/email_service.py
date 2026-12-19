
import logging
import smtplib
from email.message import EmailMessage
from urllib.parse import urlencode

from app.core.config import (
    get_email_verification_expire_hours,
    get_frontend_origin,
    get_smtp_from_email,
    get_smtp_host,
    get_smtp_port,
)

logger = logging.getLogger(__name__)


def send_verification_email(
    recipient_email: str,
    verification_token: str,
) -> None:
    verification_url = (
        f"{get_frontend_origin()}/verify-email?"
        f"{urlencode({'token': verification_token})}"
    )

    expire_hours = get_email_verification_expire_hours()
    message = EmailMessage()
    message["Subject"] = "Vérifiez votre adresse e-mail — IdeaBoard"
    message["From"] = get_smtp_from_email()
    message["To"] = recipient_email

    message.set_content(
        "Bienvenue sur IdeaBoard !\n\n"
        "Pour vérifier votre adresse e-mail, ouvrez le lien suivant :\n\n"
        f"{verification_url}\n\n"
        f"Ce lien est valable pendant {expire_hours} heures et ne peut être utilisé "
        "qu'une seule fois.\n\n"
        "Si vous n'êtes pas à l'origine de cette inscription, "
        "ignorez cet e-mail."
    )

    try:
        with smtplib.SMTP(
            host=get_smtp_host(),
            port=get_smtp_port(),
            timeout=10,
        ) as smtp:
            smtp.send_message(message)
    except (OSError, smtplib.SMTPException):
        logger.exception("Échec de l'envoi de l'e-mail de vérification.")
        raise
