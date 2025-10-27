"""Tests for transformers."""

import pytest
from src.transformers import DataTransformer


class TestDataTransformer:
    """Test data transformation functionality."""

    def test_flatten_dict(self):
        """Test flattening nested dictionary."""
        data = {
            "user": {
                "name": "John",
                "address": {
                    "city": "NYC"
                }
            }
        }
        result = DataTransformer.flatten(data, ".")
        assert result["user.name"] == "John"
        assert result["user.address.city"] == "NYC"

    def test_nest_dict(self):
        """Test nesting flat dictionary."""
        data = {
            "user.name": "John",
            "user.address.city": "NYC"
        }
        result = DataTransformer.nest(data, ".")
        assert result["user"]["name"] == "John"
        assert result["user"]["address"]["city"] == "NYC"

    def test_map_fields(self):
        """Test field mapping."""
        data = {"user_id": 1, "full_name": "John"}
        mapping = {"user_id": "id", "full_name": "name"}
        result = DataTransformer.map_fields(data, mapping)
        assert "id" in result
        assert "name" in result
        assert result["id"] == 1
        assert result["name"] == "John"

    def test_map_fields_drop_unmapped(self):
        """Test field mapping with drop unmapped."""
        data = {"user_id": 1, "full_name": "John", "extra": "data"}
        mapping = {"user_id": "id", "full_name": "name"}
        result = DataTransformer.map_fields(data, mapping, drop_unmapped=True)
        assert "id" in result
        assert "name" in result
        assert "extra" not in result

    def test_flatten_list(self):
        """Test flattening list of dictionaries."""
        data = [
            {"user": {"name": "John"}},
            {"user": {"name": "Jane"}}
        ]
        result = DataTransformer.flatten(data, ".")
        assert result[0]["user.name"] == "John"
        assert result[1]["user.name"] == "Jane"

    def test_pivot(self):
        """Test pivot operation."""
        data = [
            {"name": "John", "metric": "age", "value": 30},
            {"name": "John", "metric": "score", "value": 85},
            {"name": "Jane", "metric": "age", "value": 25}
        ]
        result = DataTransformer.pivot(data, "name", "metric", "value")
        assert result["John"]["age"] == 30
        assert result["John"]["score"] == 85
        assert result["Jane"]["age"] == 25
