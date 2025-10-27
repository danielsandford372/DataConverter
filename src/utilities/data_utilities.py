"""Additional data utilities for merge, split, deduplicate, and sample generation."""

import random
import string
from typing import Any, Dict, List, Optional
from datetime import datetime, timedelta
from ..exceptions import TransformationError


class DataUtilities:
    """Additional utility functions for data operations."""

    @staticmethod
    def merge(
        datasets: List[List[Dict]],
        merge_key: Optional[str] = None
    ) -> List[Dict]:
        """
        Merge multiple datasets.

        Args:
            datasets: List of datasets to merge
            merge_key: If specified, merge on this key (like SQL join)
                      If None, concatenate all datasets

        Returns:
            Merged dataset
        """
        try:
            if not datasets:
                return []

            if merge_key is None:
                # Simple concatenation
                result = []
                for dataset in datasets:
                    result.extend(dataset)
                return result
            else:
                # Merge on key (like inner join)
                if len(datasets) < 2:
                    return datasets[0] if datasets else []

                # Start with first dataset
                result = datasets[0]

                # Merge with each subsequent dataset
                for dataset in datasets[1:]:
                    result = DataUtilities._merge_on_key(result, dataset, merge_key)

                return result

        except Exception as e:
            raise TransformationError(f"Merge failed: {str(e)}")

    @staticmethod
    def _merge_on_key(dataset1: List[Dict], dataset2: List[Dict], key: str) -> List[Dict]:
        """Merge two datasets on a key."""
        # Create index for second dataset
        index = {record.get(key): record for record in dataset2 if key in record}

        result = []
        for record1 in dataset1:
            if key in record1 and record1[key] in index:
                # Merge records
                merged = {**record1, **index[record1[key]]}
                result.append(merged)

        return result

    @staticmethod
    def split(data: List[Dict], chunk_size: int) -> List[List[Dict]]:
        """
        Split dataset into smaller chunks.

        Args:
            data: Dataset to split
            chunk_size: Size of each chunk

        Returns:
            List of data chunks
        """
        try:
            chunks = []
            for i in range(0, len(data), chunk_size):
                chunks.append(data[i:i + chunk_size])
            return chunks

        except Exception as e:
            raise TransformationError(f"Split failed: {str(e)}")

    @staticmethod
    def deduplicate(
        data: List[Dict],
        keys: Optional[List[str]] = None
    ) -> List[Dict]:
        """
        Remove duplicate records from dataset.

        Args:
            data: Dataset to deduplicate
            keys: If specified, consider records duplicates if these keys match
                  If None, compare entire records

        Returns:
            Deduplicated dataset
        """
        try:
            seen = set()
            result = []

            for record in data:
                if keys:
                    # Create a key from specified fields
                    key_values = tuple(record.get(k) for k in keys)
                    if key_values not in seen:
                        seen.add(key_values)
                        result.append(record)
                else:
                    # Use entire record (convert to tuple for hashing)
                    try:
                        record_key = tuple(sorted(record.items()))
                        if record_key not in seen:
                            seen.add(record_key)
                            result.append(record)
                    except TypeError:
                        # If record contains unhashable types, use string representation
                        record_key = str(sorted(record.items()))
                        if record_key not in seen:
                            seen.add(record_key)
                            result.append(record)

            return result

        except Exception as e:
            raise TransformationError(f"Deduplication failed: {str(e)}")

    @staticmethod
    def generate_sample_data(schema: Dict[str, Any], count: int = 10) -> List[Dict]:
        """
        Generate sample data from a JSON schema.

        Args:
            schema: JSON schema defining the data structure
            count: Number of sample records to generate

        Returns:
            List of sample records
        """
        try:
            samples = []
            for _ in range(count):
                sample = DataUtilities._generate_from_schema(schema)
                samples.append(sample)
            return samples

        except Exception as e:
            raise TransformationError(f"Sample data generation failed: {str(e)}")

    @staticmethod
    def _generate_from_schema(schema: Dict[str, Any]) -> Any:
        """Generate a single sample value from schema."""
        schema_type = schema.get("type")

        if schema_type == "object":
            obj = {}
            properties = schema.get("properties", {})
            for key, prop_schema in properties.items():
                obj[key] = DataUtilities._generate_from_schema(prop_schema)
            return obj

        elif schema_type == "array":
            items_schema = schema.get("items", {})
            array_length = random.randint(1, 5)
            return [
                DataUtilities._generate_from_schema(items_schema)
                for _ in range(array_length)
            ]

        elif schema_type == "string":
            # Check for format hints
            format_type = schema.get("format")
            if format_type == "email":
                return DataUtilities._generate_email()
            elif format_type == "date":
                return DataUtilities._generate_date()
            elif format_type == "date-time":
                return DataUtilities._generate_datetime()
            elif format_type == "uuid":
                return DataUtilities._generate_uuid()
            else:
                return DataUtilities._generate_string()

        elif schema_type == "integer":
            minimum = schema.get("minimum", 0)
            maximum = schema.get("maximum", 1000)
            return random.randint(minimum, maximum)

        elif schema_type == "number":
            minimum = schema.get("minimum", 0.0)
            maximum = schema.get("maximum", 1000.0)
            return round(random.uniform(minimum, maximum), 2)

        elif schema_type == "boolean":
            return random.choice([True, False])

        elif schema_type == "null":
            return None

        else:
            # Default to string
            return DataUtilities._generate_string()

    @staticmethod
    def _generate_string(length: int = 10) -> str:
        """Generate random string."""
        return ''.join(random.choices(string.ascii_letters, k=length))

    @staticmethod
    def _generate_email() -> str:
        """Generate random email."""
        username = ''.join(random.choices(string.ascii_lowercase, k=8))
        domain = random.choice(['example.com', 'test.com', 'sample.org'])
        return f"{username}@{domain}"

    @staticmethod
    def _generate_date() -> str:
        """Generate random date."""
        start_date = datetime(2020, 1, 1)
        end_date = datetime(2024, 12, 31)
        time_between = end_date - start_date
        days_between = time_between.days
        random_days = random.randrange(days_between)
        random_date = start_date + timedelta(days=random_days)
        return random_date.strftime('%Y-%m-%d')

    @staticmethod
    def _generate_datetime() -> str:
        """Generate random datetime."""
        start_date = datetime(2020, 1, 1)
        end_date = datetime(2024, 12, 31)
        time_between = end_date - start_date
        seconds_between = time_between.total_seconds()
        random_seconds = random.randrange(int(seconds_between))
        random_datetime = start_date + timedelta(seconds=random_seconds)
        return random_datetime.isoformat()

    @staticmethod
    def _generate_uuid() -> str:
        """Generate random UUID-like string."""
        import uuid
        return str(uuid.uuid4())

    @staticmethod
    def aggregate(data: List[Dict], group_by: str, aggregations: Dict[str, str]) -> List[Dict]:
        """
        Perform aggregations on grouped data.

        Args:
            data: Dataset to aggregate
            group_by: Field to group by
            aggregations: Dictionary of {field: operation}
                         Operations: sum, avg, min, max, count

        Returns:
            Aggregated results
        """
        try:
            from collections import defaultdict

            # Group data
            groups = defaultdict(list)
            for record in data:
                if group_by in record:
                    key = record[group_by]
                    groups[key].append(record)

            # Perform aggregations
            results = []
            for key, records in groups.items():
                result = {group_by: key}

                for field, operation in aggregations.items():
                    values = [r.get(field) for r in records if field in r and r.get(field) is not None]

                    if not values:
                        result[f"{field}_{operation}"] = None
                        continue

                    if operation == "sum":
                        result[f"{field}_sum"] = sum(values)
                    elif operation == "avg":
                        result[f"{field}_avg"] = sum(values) / len(values)
                    elif operation == "min":
                        result[f"{field}_min"] = min(values)
                    elif operation == "max":
                        result[f"{field}_max"] = max(values)
                    elif operation == "count":
                        result[f"{field}_count"] = len(values)

                results.append(result)

            return results

        except Exception as e:
            raise TransformationError(f"Aggregation failed: {str(e)}")
