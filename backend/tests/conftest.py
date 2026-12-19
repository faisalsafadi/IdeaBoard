
import os

import pytest
from dotenv import load_dotenv
from sqlalchemy.engine import make_url

# Charger la configuration locale avant tout import de l'application.
load_dotenv()

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise RuntimeError("DATABASE_URL est absente.")

configured_url = make_url(database_url)

# Interdire toute base autre que celles explicitement autorisées.
if configured_url.database not in {"ideaboard", "ideaboard_test"}:
    raise RuntimeError(
        "Base de données non autorisée pour les tests."
    )

# Rediriger systématiquement les tests vers la base dédiée.
test_url = configured_url.set(database="ideaboard_test")
os.environ["DATABASE_URL"] = test_url.render_as_string(
    hide_password=False
)

# Importer les modèles et le moteur seulement après la redirection.
from app.core.database import engine
from app.models import Base


@pytest.fixture(scope="session", autouse=True)
def prepare_test_database():
    if engine.url.database != "ideaboard_test":
        raise RuntimeError(
            "Sécurité : pytest ne peut utiliser que ideaboard_test."
        )

    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    yield

    Base.metadata.drop_all(bind=engine)
