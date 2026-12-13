import sqlite3
from pathlib import Path


def get_connection(db_path):
    """Get a database connection."""
    db_file = Path(db_path)
    if not db_file.exists():
        db_file.parent.mkdir(parents=True, exist_ok=True)
    
    conn = sqlite3.connect(db_path)
    return conn


def init_db(db_path):
    """Initialize the database with items table."""
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()
