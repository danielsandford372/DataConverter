"""Tests for format converters."""

import pytest
from src.converters import FormatConverter
from src.exceptions import ConversionError, UnsupportedFormatError


class TestFormatConverter:
    """Test format conversion functionality."""

    def test_json_to_csv(self):
        """Test JSON to CSV conversion."""
        json_data = '[{"name": "John", "age": 30}, {"name": "Jane", "age": 25}]'
        result = FormatConverter.convert(json_data, "json", "csv")
        assert "name,age" in result
        assert "John" in result
        assert "Jane" in result

    def test_csv_to_json(self):
        """Test CSV to JSON conversion."""
        csv_data = "name,age\nJohn,30\nJane,25"
        result = FormatConverter.convert(csv_data, "csv", "json")
        assert "John" in result
        assert "Jane" in result

    def test_json_to_yaml(self):
        """Test JSON to YAML conversion."""
        json_data = '{"name": "John", "age": 30}'
        result = FormatConverter.convert(json_data, "json", "yaml")
        assert "name: John" in result
        assert "age: 30" in result

    def test_yaml_to_json(self):
        """Test YAML to JSON conversion."""
        yaml_data = "name: John\nage: 30"
        result = FormatConverter.convert(yaml_data, "yaml", "json")
        assert "John" in result
        assert "30" in result

    def test_json_to_xml(self):
        """Test JSON to XML conversion."""
        json_data = '{"name": "John", "age": 30}'
        result = FormatConverter.convert(json_data, "json", "xml")
        assert "<name>John</name>" in result
        assert "<age>30</age>" in result

    def test_unsupported_format(self):
        """Test unsupported format raises error."""
        with pytest.raises(UnsupportedFormatError):
            FormatConverter.convert('{"test": 1}', "json", "pdf")

    def test_invalid_json(self):
        """Test invalid JSON raises error."""
        with pytest.raises(ConversionError):
            FormatConverter.convert("invalid json", "json", "csv")
