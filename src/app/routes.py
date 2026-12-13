from fastapi import APIRouter, HTTPException, status, Request
from app.db import get_connection, init_db
from app.models import ItemCreate, ItemOut
from datetime import datetime
from pathlib import Path

router = APIRouter()


@router.post("/items", response_model=ItemOut, status_code=status.HTTP_201_CREATED)
def create_item(request: Request, item: ItemCreate):
    """Create a new item."""
    db_path = request.app.state.db_path
    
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


@router.get("/items", response_model=list[ItemOut])
def get_items(request: Request):
    """Get all items."""
    db_path = request.app.state.db_path
    
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, title, created_at FROM items ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    
    return [ItemOut(id=row[0], title=row[1], created_at=row[2]) for row in rows]


@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(request: Request, item_id: int):
    """Delete an item by ID."""
    db_path = request.app.state.db_path
    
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
