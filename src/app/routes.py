from fastapi import APIRouter, HTTPException, status, Depends
from app.db import get_connection, init_db
from app.models import ItemCreate, ItemOut
from datetime import datetime
from typing import Optional

router = APIRouter()


def get_db(db_path: str):
    """Dependency to get database connection."""
    conn = get_connection(db_path)
    return conn


@router.post("/api/items", response_model=ItemOut, status_code=status.HTTP_201_CREATED)
def create_item(item: ItemCreate, db_path: str = Depends(lambda: None)):
    """Create a new item."""
    # Get db_path from app state or use default
    import os
    db_path = os.getenv("DATABASE_PATH", "./data/app.db")
    
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    # Generate unique ID to avoid conflicts
    existing_items = cursor.execute("SELECT id FROM items").fetchall()
    if existing_items:
        max_id = max(row[0] for row in existing_items)
        new_id = max_id + 1
    else:
        new_id = 1
    
    created_at = datetime.utcnow().isoformat()
    
    cursor.execute(
        "INSERT INTO items (id, title, created_at) VALUES (?, ?, ?)",
        (new_id, item.title, created_at)
    )
    conn.commit()
    conn.close()
    
    return ItemOut(id=new_id, title=item.title, created_at=created_at)


@router.get("/api/items", response_model=list[ItemOut])
def get_items():
    """Get all items."""
    import os
    db_path = os.getenv("DATABASE_PATH", "./data/app.db")
    
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, title, created_at FROM items ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    
    return [ItemOut(id=row[0], title=row[1], created_at=row[2]) for row in rows]


@router.delete("/api/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    """Delete an item by ID."""
    import os
    db_path = os.getenv("DATABASE_PATH", "./data/app.db")
    
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id FROM items WHERE id = ?", (item_id,))
    row = cursor.fetchone()
    
    if not row:
        conn.close()
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    
    cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()
    
    return None
