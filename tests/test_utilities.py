"""Tests for utilities."""

import pytest
from src.utilities import DataUtilities


class TestDataUtilities:
    """Test utility functions."""

    def test_merge_concatenate(self):
        """Test merging datasets by concatenation."""
        dataset1 = [{"id": 1, "name": "John"}]
        dataset2 = [{"id": 2, "name": "Jane"}]
        result = DataUtilities.merge([dataset1, dataset2])
        assert len(result) == 2
        assert result[0]["id"] == 1
        assert result[1]["id"] == 2

    def test_merge_on_key(self):
        """Test merging datasets on a key."""
        dataset1 = [{"id": 1, "name": "John"}, {"id": 2, "name": "Jane"}]
        dataset2 = [{"id": 1, "email": "john@example.com"}, {"id": 2, "email": "jane@example.com"}]
        result = DataUtilities.merge([dataset1, dataset2], merge_key="id")
        assert len(result) == 2
        assert result[0]["name"] == "John"
        assert result[0]["email"] == "john@example.com"

    def test_split(self):
        """Test splitting dataset into chunks."""
        data = [{"id": i} for i in range(10)]
        result = DataUtilities.split(data, 3)
        assert len(result) == 4  # 3 full chunks + 1 partial
        assert len(result[0]) == 3
        assert len(result[-1]) == 1

    def test_deduplicate_full_record(self):
        """Test deduplication of full records."""
        data = [
            {"id": 1, "name": "John"},
            {"id": 2, "name": "Jane"},
            {"id": 1, "name": "John"}
        ]
        result = DataUtilities.deduplicate(data)
        assert len(result) == 2

    def test_deduplicate_by_keys(self):
        """Test deduplication by specific keys."""
        data = [
            {"id": 1, "name": "John", "version": 1},
            {"id": 1, "name": "John", "version": 2},
            {"id": 2, "name": "Jane", "version": 1}
        ]
        result = DataUtilities.deduplicate(data, keys=["id", "name"])
        assert len(result) == 2

    def test_generate_sample_data(self):
        """Test sample data generation."""
        schema = {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer", "minimum": 18, "maximum": 80}
            }
        }
        result = DataUtilities.generate_sample_data(schema, count=5)
        assert len(result) == 5
        assert "name" in result[0]
        assert "age" in result[0]
        assert isinstance(result[0]["age"], int)
        assert 18 <= result[0]["age"] <= 80

    def test_generate_sample_with_email(self):
        """Test sample generation with email format."""
        schema = {
            "type": "object",
            "properties": {
                "email": {"type": "string", "format": "email"}
            }
        }
        result = DataUtilities.generate_sample_data(schema, count=1)
        assert "@" in result[0]["email"]

    def test_aggregate(self):
        """Test aggregation functionality."""
        data = [
            {"dept": "IT", "salary": 50000},
            {"dept": "IT", "salary": 60000},
            {"dept": "HR", "salary": 45000}
        ]
        result = DataUtilities.aggregate(
            data,
            group_by="dept",
            aggregations={"salary": "sum"}
        )
        it_dept = [r for r in result if r["dept"] == "IT"][0]
        assert it_dept["salary_sum"] == 110000
