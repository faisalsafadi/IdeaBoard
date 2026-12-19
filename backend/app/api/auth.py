
from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.rate_limiter import rate_limiter
from app.schemas.auth import (
    RegisterRequest,
    RegisterResponse,
    VerifyEmailRequest,
    VerifyEmailResponse,
)
from app.services.registration_service import (
    EmailAlreadyRegisteredError,
    InvalidVerificationTokenError,
    register_user,
    verify_user_email,
)

DbSession = Depends(get_db)

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["auth"],
)


@router.post(
    "/register",
    response_model=RegisterResponse,
)
def register(
    payload: RegisterRequest,
    request: Request,
    db: Session = DbSession,
) -> RegisterResponse | JSONResponse:
    client_ip = request.client.host if request.client else "unknown"
    rate_limit_key = f"register:{client_ip}"

    retry_after = rate_limiter.get_retry_after(
        key=rate_limit_key,
        limit=5,
        window_seconds=3600,
    )

    if retry_after is not None:
        return JSONResponse(
            status_code=429,
            headers={"Retry-After": str(retry_after)},
            content={
                "error": {
                    "code": "RATE_LIMIT_EXCEEDED",
                    "message": "Trop de demandes. Réessayez plus tard.",
                }
            },
        )

    try:
        register_user(
            db=db,
            email=str(payload.email),
            password=payload.password,
        )
    except EmailAlreadyRegisteredError:
        pass
    else:
        rate_limiter.record(rate_limit_key)

    return RegisterResponse(
        message=(
            "Si l'inscription est possible, "
            "un e-mail de vérification sera envoyé."
        )
    )

@router.post(
    "/verify-email",
    response_model=VerifyEmailResponse,
)
def verify_email(
    payload: VerifyEmailRequest,
    request: Request,
    db: Session = DbSession,
) -> VerifyEmailResponse | JSONResponse:
    client_ip = request.client.host if request.client else "unknown"
    rate_limit_key = f"verify-email:{client_ip}"

    retry_after = rate_limiter.get_retry_after(
        key=rate_limit_key,
        limit=5,
        window_seconds=900,
    )

    if retry_after is not None:
        return JSONResponse(
            status_code=429,
            headers={"Retry-After": str(retry_after)},
            content={
                "error": {
                    "code": "RATE_LIMIT_EXCEEDED",
                    "message": "Trop de demandes. Réessayez plus tard.",
                }
            },
        )

    try:
        verify_user_email(
            db=db,
            token=payload.token,
        )
    except InvalidVerificationTokenError:
        rate_limiter.record(rate_limit_key)
        return JSONResponse(
            status_code=400,
            content={
                "error": {
                    "code": "INVALID_VERIFICATION_TOKEN",
                    "message": "Le lien de vérification est invalide ou expiré.",
                }
            },
        )

    return VerifyEmailResponse(
        message="Adresse e-mail vérifiée avec succès."
    )