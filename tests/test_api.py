"""Tests for API endpoints."""

import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


class TestAPI:
    """Test API endpoints."""

    def test_root_endpoint(self):
        """Test root endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "LabKit" in data["message"]

    def test_health_check(self):
        """Test health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["tech_stack"] == "LabKit"

    def test_convert_endpoint(self):
        """Test format conversion endpoint."""
        response = client.post("/convert", json={
            "data": '{"name": "John", "age": 30}',
            "source_format": "json",
            "target_format": "yaml"
        })
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "name: John" in data["data"]

    def test_validate_endpoint(self):
        """Test validation endpoint."""
        response = client.post("/validate", json={
            "data": '{"name": "John", "age": 30}',
            "data_format": "json",
            "schema": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "age": {"type": "integer"}
                }
            }
        })
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["valid"] is True

    def test_normalize_endpoint(self):
        """Test normalization endpoint."""
        response = client.post("/normalize", json={
            "data": '[{"name": "  JOHN  ", "age": "30"}]',
            "data_format": "json",
            "trim_whitespace": True,
            "convert_types": True,
            "fix_casing": "title"
        })
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    def test_flatten_endpoint(self):
        """Test flatten endpoint."""
        response = client.post("/flatten", json={
            "data": '{"user": {"name": "John", "age": 30}}',
            "data_format": "json",
            "separator": "."
        })
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    def test_filter_endpoint(self):
        """Test filter endpoint."""
        response = client.post("/filter", json={
            "data": '[{"name": "John", "age": 30}, {"name": "Jane", "age": 25}]',
            "data_format": "json",
            "conditions": [
                {"field": "age", "operator": "gt", "value": 26}
            ]
        })
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    def test_sort_endpoint(self):
        """Test sort endpoint."""
        response = client.post("/sort", json={
            "data": '[{"name": "John", "age": 30}, {"name": "Jane", "age": 25}]',
            "data_format": "json",
            "sort_by": "age",
            "order": "asc"
        })
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    def test_deduplicate_endpoint(self):
        """Test deduplicate endpoint."""
        response = client.post("/deduplicate", json={
            "data": '[{"id": 1, "name": "John"}, {"id": 1, "name": "John"}]',
            "data_format": "json",
            "keys": ["id"]
        })
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    def test_generate_sample_endpoint(self):
        """Test generate sample endpoint."""
        response = client.post("/generate-sample", json={
            "schema": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "age": {"type": "integer"}
                }
            },
            "count": 5,
            "output_format": "json"
        })
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    def test_invalid_conversion(self):
        """Test invalid conversion returns error."""
        response = client.post("/convert", json={
            "data": "invalid json",
            "source_format": "json",
            "target_format": "csv"
        })
        assert response.status_code == 400
