"""Tests for validators."""

import pytest
from src.validators import SchemaValidator
from src.exceptions import ValidationError


class TestSchemaValidator:
    """Test schema validation functionality."""

    def test_valid_data(self):
        """Test validation with valid data."""
        data = {"name": "John", "age": 30}
        schema = {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"}
            }
        }
        result = SchemaValidator.validate(data, schema)
        assert result["valid"] is True

    def test_invalid_data(self):
        """Test validation with invalid data."""
        data = {"name": "John", "age": "thirty"}
        schema = {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"}
            }
        }
        result = SchemaValidator.validate(data, schema)
        assert result["valid"] is False
        assert len(result["errors"]) > 0

    def test_missing_required_field(self):
        """Test validation with missing required field."""
        data = {"name": "John"}
        schema = {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"}
            },
            "required": ["name", "age"]
        }
        result = SchemaValidator.validate(data, schema)
        assert result["valid"] is False

    def test_generate_schema_from_sample(self):
        """Test schema generation from sample data."""
        sample = {"name": "John", "age": 30, "active": True}
        schema = SchemaValidator.create_schema_from_sample(sample)
        assert schema["type"] == "object"
        assert "name" in schema["properties"]
        assert schema["properties"]["age"]["type"] == "integer"
        assert schema["properties"]["active"]["type"] == "boolean"
