import pytest
from pathlib import Path
import tempfile
import shutil
from fastapi.testclient import TestClient

@pytest.fixture(scope="session")
def app_db_path():
    """Create a temporary database path for testing."""
    tmp_dir = tempfile.mkdtemp()
    db_path = Path(tmp_dir) / "app.db"
    yield str(db_path)
    # Cleanup after tests
    if Path(tmp_dir).exists():
        shutil.rmtree(tmp_dir)

@pytest.fixture(scope="function")
def app_db(app_db_path):
    """Create and initialize a fresh database for each test."""
    from app.db import init_db
    
    db_path = Path(app_db_path)
    if not db_path.exists():
        init_db(db_path)
    
    yield db_path
    
    # Cleanup after test
    if db_path.exists():
        db_path.unlink()

@pytest.fixture(scope="function")
def client(app_db):
    """Create a FastAPI test client with fresh database."""
    from app.main import app
    
    # Store db_path in app state for routes to access
    app.state.db_path = str(app_db)
    
    return TestClient(app)
