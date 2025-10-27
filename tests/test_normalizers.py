"""Tests for normalizers."""

import pytest
from src.normalizers import DataNormalizer


class TestDataNormalizer:
    """Test data normalization functionality."""

    def test_trim_whitespace(self):
        """Test whitespace trimming."""
        data = {"name": "  John  ", "age": 30}
        result = DataNormalizer.normalize(data, trim_whitespace=True)
        assert result["name"] == "John"

    def test_convert_types(self):
        """Test type conversion."""
        data = {"name": "John", "age": "30", "active": "true"}
        result = DataNormalizer.normalize(data, convert_types=True)
        assert result["age"] == 30
        assert result["active"] is True

    def test_handle_nulls(self):
        """Test null handling."""
        data = {"name": "John", "value": "null", "other": "none"}
        result = DataNormalizer.normalize(data, handle_nulls=True)
        assert result["value"] is None
        assert result["other"] is None

    def test_fix_casing_lower(self):
        """Test lowercase conversion."""
        data = {"name": "JOHN DOE"}
        result = DataNormalizer.normalize(data, fix_casing="lower")
        assert result["name"] == "john doe"

    def test_fix_casing_upper(self):
        """Test uppercase conversion."""
        data = {"name": "john doe"}
        result = DataNormalizer.normalize(data, fix_casing="upper")
        assert result["name"] == "JOHN DOE"

    def test_fix_casing_title(self):
        """Test title case conversion."""
        data = {"name": "john doe"}
        result = DataNormalizer.normalize(data, fix_casing="title")
        assert result["name"] == "John Doe"

    def test_normalize_list(self):
        """Test normalizing a list of records."""
        data = [
            {"name": "  JOHN  ", "age": "30"},
            {"name": "  JANE  ", "age": "25"}
        ]
        result = DataNormalizer.normalize(
            data,
            trim_whitespace=True,
            convert_types=True,
            fix_casing="title"
        )
        assert result[0]["name"] == "John"
        assert result[0]["age"] == 30
        assert result[1]["name"] == "Jane"
