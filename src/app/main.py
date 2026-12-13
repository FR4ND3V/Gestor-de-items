from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from app.config import get_config
from app.routes import router
from app.db import init_db
from pathlib import Path

config = get_config()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database on startup."""
    db_path = config["database_path"]
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    init_db(db_path)
    app.state.db_path = db_path
    yield


app = FastAPI(title="Atomico API", lifespan=lifespan)

# Include API router with /api prefix
app.include_router(router, prefix="/api")


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def root(request: Request):
    """Serve the HTML frontend."""
    static_dir = Path(__file__).parent / "static"
    index_path = static_dir / "index.html"

    if index_path.exists():
        return HTMLResponse(content=index_path.read_text(encoding="utf-8"))

    return HTMLResponse(content="<h1>Atomico API - No frontend available yet</h1>")
