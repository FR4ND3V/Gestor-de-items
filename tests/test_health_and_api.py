import pytest


class TestHealthEndpoint:
    """Tests for the /health endpoint."""
    
    def test_get_health_returns_ok(self, client):
        """Test GET /health returns 200 with status ok."""
        response = client.get("/health")
        
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}


class TestItemsEndpoints:
    """Tests for the /api/items endpoints."""
    
    def test_post_item_creates_new_item(self, client):
        """Test POST /api/items creates a new item with 201 status."""
        response = client.post("/api/items", json={"title": "Test Item"})
        
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Test Item"
        assert "id" in data
        assert "created_at" in data
    
    def test_get_items_returns_list(self, client):
        """Test GET /api/items returns list of items with 200 status."""
        # Create an item first
        client.post("/api/items", json={"title": "Item 1"})
        
        response = client.get("/api/items")
        
        assert response.status_code == 200
        items = response.json()
        assert isinstance(items, list)
        assert len(items) >= 1
    
    def test_delete_item_returns_204(self, client):
        """Test DELETE /api/items/{item_id} returns 204 if item exists."""
        # Create an item first
        create_response = client.post("/api/items", json={"title": "Item to Delete"})
        item_id = create_response.json()["id"]
        
        delete_response = client.delete(f"/api/items/{item_id}")
        
        assert delete_response.status_code == 204
    
    def test_delete_item_returns_404_if_not_found(self, client):
        """Test DELETE /api/items/{item_id} returns 404 if item doesn't exist."""
        response = client.delete("/api/items/999")
        
        assert response.status_code == 404
    
    def test_post_item_validation_422(self, client):
        """Test POST /api/items with invalid title returns 422."""
        # Empty title should fail validation
        response = client.post("/api/items", json={"title": ""})
        
        assert response.status_code == 422
        
        # Title too long should fail validation
        response = client.post("/api/items", json={"title": "x" * 121})
        
        assert response.status_code == 422
    
    def test_database_isolation_between_routes(self, client):
        """Test that database state is isolated between different routes."""
        # Create items in one request
        client.post("/api/items", json={"title": "Item A"})
        client.post("/api/items", json={"title": "Item B"})
        
        # Get all items
        get_response = client.get("/api/items")
        assert len(get_response.json()) == 2
        
        # Delete one item
        first_item_id = get_response.json()[0]["id"]
        client.delete(f"/api/items/{first_item_id}")
        
        # Verify only one item remains
        get_response = client.get("/api/items")
        assert len(get_response.json()) == 1
