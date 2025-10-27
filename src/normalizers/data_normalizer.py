"""Data normalization and cleaning utilities."""

import re
from typing import Any, Dict, List, Union, Optional
from dateutil import parser as date_parser
from datetime import datetime
from ..exceptions import NormalizationError


class DataNormalizer:
    """Handles data normalization and cleaning operations."""

    @staticmethod
    def normalize(
        data: Union[Dict, List],
        trim_whitespace: bool = True,
        standardize_dates: bool = True,
        convert_types: bool = True,
        handle_nulls: bool = True,
        fix_casing: Optional[str] = None
    ) -> Union[Dict, List]:
        """
        Normalize data with various cleaning operations.

        Args:
            data: Data to normalize
            trim_whitespace: Remove leading/trailing whitespace
            standardize_dates: Convert dates to ISO format
            convert_types: Convert string representations to proper types
            handle_nulls: Standardize null value representations
            fix_casing: Fix string casing ('lower', 'upper', 'title', None)

        Returns:
            Normalized data
        """
        try:
            if isinstance(data, list):
                return [
                    DataNormalizer._normalize_item(
                        item, trim_whitespace, standardize_dates,
                        convert_types, handle_nulls, fix_casing
                    )
                    for item in data
                ]
            else:
                return DataNormalizer._normalize_item(
                    data, trim_whitespace, standardize_dates,
                    convert_types, handle_nulls, fix_casing
                )
        except Exception as e:
            raise NormalizationError(f"Normalization failed: {str(e)}")

    @staticmethod
    def _normalize_item(
        item: Any,
        trim_whitespace: bool,
        standardize_dates: bool,
        convert_types: bool,
        handle_nulls: bool,
        fix_casing: Optional[str]
    ) -> Any:
        """Normalize a single item."""
        if isinstance(item, dict):
            return {
                key: DataNormalizer._normalize_value(
                    value, trim_whitespace, standardize_dates,
                    convert_types, handle_nulls, fix_casing
                )
                for key, value in item.items()
            }
        elif isinstance(item, list):
            return [
                DataNormalizer._normalize_value(
                    value, trim_whitespace, standardize_dates,
                    convert_types, handle_nulls, fix_casing
                )
                for value in item
            ]
        else:
            return DataNormalizer._normalize_value(
                item, trim_whitespace, standardize_dates,
                convert_types, handle_nulls, fix_casing
            )

    @staticmethod
    def _normalize_value(
        value: Any,
        trim_whitespace: bool,
        standardize_dates: bool,
        convert_types: bool,
        handle_nulls: bool,
        fix_casing: Optional[str]
    ) -> Any:
        """Normalize a single value."""
        # Handle nulls
        if handle_nulls:
            if value in ["null", "NULL", "None", "none", "nil", "NIL", ""]:
                return None
            if value is None:
                return None

        # Handle strings
        if isinstance(value, str):
            # Trim whitespace
            if trim_whitespace:
                value = value.strip()

            # Fix casing
            if fix_casing:
                if fix_casing == "lower":
                    value = value.lower()
                elif fix_casing == "upper":
                    value = value.upper()
                elif fix_casing == "title":
                    value = value.title()

            # Convert types from strings
            if convert_types:
                converted = DataNormalizer._try_convert_type(value)
                if converted is not None:
                    value = converted

            # Standardize dates
            if standardize_dates and isinstance(value, str):
                date_value = DataNormalizer._try_parse_date(value)
                if date_value:
                    return date_value

        # Recursively handle nested structures
        elif isinstance(value, dict):
            return {
                k: DataNormalizer._normalize_value(
                    v, trim_whitespace, standardize_dates,
                    convert_types, handle_nulls, fix_casing
                )
                for k, v in value.items()
            }
        elif isinstance(value, list):
            return [
                DataNormalizer._normalize_value(
                    v, trim_whitespace, standardize_dates,
                    convert_types, handle_nulls, fix_casing
                )
                for v in value
            ]

        return value

    @staticmethod
    def _try_convert_type(value: str) -> Optional[Any]:
        """Try to convert string to appropriate type."""
        if not isinstance(value, str):
            return None

        value_lower = value.lower()

        # Boolean
        if value_lower == "true":
            return True
        if value_lower == "false":
            return False

        # Number
        try:
            # Try integer first
            if "." not in value and "e" not in value_lower:
                return int(value)
            else:
                return float(value)
        except ValueError:
            pass

        return None

    @staticmethod
    def _try_parse_date(value: str) -> Optional[str]:
        """Try to parse and standardize date string."""
        if not isinstance(value, str):
            return None

        # Common date patterns
        date_patterns = [
            r'\d{4}-\d{2}-\d{2}',  # YYYY-MM-DD
            r'\d{2}/\d{2}/\d{4}',  # MM/DD/YYYY or DD/MM/YYYY
            r'\d{2}-\d{2}-\d{4}',  # MM-DD-YYYY or DD-MM-YYYY
        ]

        # Check if string looks like a date
        is_date_like = any(re.search(pattern, value) for pattern in date_patterns)

        if is_date_like:
            try:
                parsed_date = date_parser.parse(value, fuzzy=False)
                # Return ISO format
                return parsed_date.isoformat()
            except (ValueError, OverflowError):
                pass

        return None

    @staticmethod
    def deduplicate_fields(data: Union[Dict, List]) -> Union[Dict, List]:
        """Remove duplicate fields with same values."""
        if isinstance(data, list):
            return [DataNormalizer._deduplicate_dict(item) if isinstance(item, dict) else item for item in data]
        elif isinstance(data, dict):
            return DataNormalizer._deduplicate_dict(data)
        return data

    @staticmethod
    def _deduplicate_dict(d: Dict) -> Dict:
        """Remove duplicate key-value pairs from dict."""
        seen = {}
        result = {}

        for key, value in d.items():
            # Recursively handle nested dicts
            if isinstance(value, dict):
                value = DataNormalizer._deduplicate_dict(value)
            elif isinstance(value, list):
                value = [
                    DataNormalizer._deduplicate_dict(item) if isinstance(item, dict) else item
                    for item in value
                ]

            # Convert value to hashable type for comparison
            try:
                value_hash = str(value)
                if value_hash not in seen.values():
                    result[key] = value
                    seen[key] = value_hash
            except:
                # If we can't hash it, just include it
                result[key] = value

        return result
