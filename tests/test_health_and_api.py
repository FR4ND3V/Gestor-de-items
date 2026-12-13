import pytest


class TestHealthEndpoint:
    """Tests for the /health endpoint."""
    
    def test_get_health_returns_ok(self, client):
        """Test GET /health returns 200 with status ok."""
        response = client.get("/health")
        
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
