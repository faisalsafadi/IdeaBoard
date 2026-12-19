
from fastapi import FastAPI

from app.api.auth import router as auth_router

app = FastAPI(
    title="IdeaBoard API",
    description="API backend de l'application IdeaBoard",
    version="0.1.0",
)

app.include_router(auth_router)


@app.get("/")
def root():
    return {"message": "Bienvenue sur IdeaBoard API"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
