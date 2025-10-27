"""Tests for filters."""

import pytest
from src.filters import DataFilter


class TestDataFilter:
    """Test filtering and sorting functionality."""

    def test_filter_equals(self):
        """Test filtering with equals operator."""
        data = [
            {"name": "John", "age": 30},
            {"name": "Jane", "age": 25}
        ]
        conditions = [{"field": "name", "operator": "eq", "value": "John"}]
        result = DataFilter.filter(data, conditions)
        assert len(result) == 1
        assert result[0]["name"] == "John"

    def test_filter_greater_than(self):
        """Test filtering with greater than operator."""
        data = [
            {"name": "John", "age": 30},
            {"name": "Jane", "age": 25}
        ]
        conditions = [{"field": "age", "operator": "gt", "value": 26}]
        result = DataFilter.filter(data, conditions)
        assert len(result) == 1
        assert result[0]["name"] == "John"

    def test_filter_contains(self):
        """Test filtering with contains operator."""
        data = [
            {"name": "John Doe", "age": 30},
            {"name": "Jane Smith", "age": 25}
        ]
        conditions = [{"field": "name", "operator": "contains", "value": "Doe"}]
        result = DataFilter.filter(data, conditions)
        assert len(result) == 1
        assert result[0]["name"] == "John Doe"

    def test_filter_multiple_conditions(self):
        """Test filtering with multiple conditions."""
        data = [
            {"name": "John", "age": 30, "dept": "IT"},
            {"name": "Jane", "age": 25, "dept": "IT"},
            {"name": "Bob", "age": 35, "dept": "HR"}
        ]
        conditions = [
            {"field": "dept", "operator": "eq", "value": "IT"},
            {"field": "age", "operator": "gt", "value": 26}
        ]
        result = DataFilter.filter(data, conditions)
        assert len(result) == 1
        assert result[0]["name"] == "John"

    def test_filter_with_limit(self):
        """Test filtering with limit."""
        data = [
            {"name": "John", "age": 30},
            {"name": "Jane", "age": 25},
            {"name": "Bob", "age": 35}
        ]
        result = DataFilter.filter(data, [], limit=2)
        assert len(result) == 2

    def test_sort_ascending(self):
        """Test sorting in ascending order."""
        data = [
            {"name": "John", "age": 30},
            {"name": "Jane", "age": 25},
            {"name": "Bob", "age": 35}
        ]
        result = DataFilter.sort(data, "age", "asc")
        assert result[0]["age"] == 25
        assert result[1]["age"] == 30
        assert result[2]["age"] == 35

    def test_sort_descending(self):
        """Test sorting in descending order."""
        data = [
            {"name": "John", "age": 30},
            {"name": "Jane", "age": 25},
            {"name": "Bob", "age": 35}
        ]
        result = DataFilter.sort(data, "age", "desc")
        assert result[0]["age"] == 35
        assert result[1]["age"] == 30
        assert result[2]["age"] == 25

    def test_distinct(self):
        """Test getting distinct values."""
        data = [
            {"dept": "IT"},
            {"dept": "HR"},
            {"dept": "IT"}
        ]
        result = DataFilter.distinct(data, "dept")
        assert len(result) == 2
        assert "IT" in result
        assert "HR" in result

    def test_group_by(self):
        """Test grouping by field."""
        data = [
            {"name": "John", "dept": "IT"},
            {"name": "Jane", "dept": "IT"},
            {"name": "Bob", "dept": "HR"}
        ]
        result = DataFilter.group_by(data, "dept")
        assert len(result["IT"]) == 2
        assert len(result["HR"]) == 1
