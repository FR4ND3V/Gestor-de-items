import pytest
from pathlib import Path
import tempfile
import shutil
from fastapi.testclient import TestClient


@pytest.fixture(scope="session")
def tmp_dir():
    """Create a single temporary directory for the whole test session."""
    d = tempfile.mkdtemp()
    yield d
    shutil.rmtree(d, ignore_errors=True)


@pytest.fixture(scope="function")
def app_db(tmp_dir):
    """Create and initialize a fresh database for each test function."""
    from app.db import init_db

    db_path = Path(tmp_dir) / "test_app.db"

    # Remove any leftover db from a previous test
    if db_path.exists():
        db_path.unlink()

    # Always initialize a clean database
    init_db(str(db_path))

    yield db_path

    # Cleanup after test
    if db_path.exists():
        db_path.unlink()


@pytest.fixture(scope="function")
def client(app_db):
    """Create a FastAPI test client with fresh database."""
    from app.main import app

    # Override db_path in app state before the lifespan runs
    app.state.db_path = str(app_db)

    with TestClient(app, raise_server_exceptions=True) as c:
        # Re-set after lifespan startup (lifespan would overwrite with config default)
        app.state.db_path = str(app_db)
        yield c
