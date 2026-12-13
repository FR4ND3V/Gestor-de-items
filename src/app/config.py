import os
from pathlib import Path

def get_config():
    """Load configuration from environment variables with sensible defaults."""
    app_env = os.getenv("APP_ENV", "dev")
    database_path = os.getenv("DATABASE_PATH", "./data/app.db")
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", 8000))
    
    return {
        "app_env": app_env,
        "database_path": database_path,
        "host": host,
        "port": port,
    }
