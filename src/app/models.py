from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    """Model for creating an item."""
    title: str = Field(..., min_length=1, max_length=120)


class ItemOut(BaseModel):
    """Model for returning an item."""
    id: int
    title: str
    created_at: str
