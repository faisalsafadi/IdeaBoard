from fastapi import FastAPI

app = FastAPI(
    title="IdeaBoard API",
    description="API backend de l'application IdeaBoard",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "Bienvenue sur IdeaBoard API"}


@app.get("/health")
def health_check():
    return {"status": "ok"}