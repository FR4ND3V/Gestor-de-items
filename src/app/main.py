from fastapi import FastAPI, Request
from app.config import get_config
from app.routes import router
import os

config = get_config()

app = FastAPI(title="Atomico API")

# Include router for items endpoints with prefix="/api"
app.include_router(router, prefix="/api")


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok"}


@app.get("/")
def root(request: Request):
    """Serve the HTML frontend."""
    from pathlib import Path
    static_dir = Path(__file__).parent.parent / "static"
    index_path = static_dir / "index.html"
    
    if index_path.exists():
        return {"html": index_path.read_text(encoding="utf-8")}
    
    return {"message": "Atomico API - No frontend available yet"}
