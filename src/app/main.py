from fastapi import FastAPI
from app.config import get_config

config = get_config()

app = FastAPI(title="Atomico API")


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok"}
