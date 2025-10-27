"""Data filtering and sorting utilities."""

import operator
from typing import Any, Dict, List, Optional
from ..exceptions import TransformationError


class DataFilter:
    """Handles data filtering and sorting operations."""

    # Operator mapping
    OPERATORS = {
        "eq": operator.eq,
        "ne": operator.ne,
        "lt": operator.lt,
        "le": operator.le,
        "gt": operator.gt,
        "ge": operator.ge,
        "contains": lambda a, b: b in a if isinstance(a, (str, list)) else False,
        "startswith": lambda a, b: a.startswith(b) if isinstance(a, str) else False,
        "endswith": lambda a, b: a.endswith(b) if isinstance(a, str) else False,
        "in": lambda a, b: a in b if isinstance(b, list) else False,
    }

    @staticmethod
    def filter(
        data: List[Dict],
        conditions: List[Dict[str, Any]],
        limit: Optional[int] = None,
        offset: int = 0
    ) -> List[Dict]:
        """
        Filter data based on conditions.

        Args:
            data: List of records to filter
            conditions: List of filter conditions
                Each condition: {"field": "name", "operator": "eq", "value": "John"}
            limit: Maximum number of results
            offset: Number of results to skip

        Returns:
            Filtered data

        Example conditions:
            [
                {"field": "age", "operator": "gt", "value": 18},
                {"field": "name", "operator": "contains", "value": "John"}
            ]
        """
        try:
            filtered = data

            # Apply each condition
            for condition in conditions:
                field = condition.get("field")
                op = condition.get("operator", "eq")
                value = condition.get("value")

                if not field or op not in DataFilter.OPERATORS:
                    continue

                operator_func = DataFilter.OPERATORS[op]
                filtered = [
                    record for record in filtered
                    if DataFilter._evaluate_condition(record, field, operator_func, value)
                ]

            # Apply pagination
            if offset:
                filtered = filtered[offset:]

            if limit:
                filtered = filtered[:limit]

            return filtered

        except Exception as e:
            raise TransformationError(f"Filtering failed: {str(e)}")

    @staticmethod
    def _evaluate_condition(record: Dict, field: str, operator_func, value: Any) -> bool:
        """Evaluate a single filter condition on a record."""
        # Support nested field access with dot notation
        field_parts = field.split(".")
        current = record

        for part in field_parts:
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                return False

        try:
            return operator_func(current, value)
        except (TypeError, AttributeError):
            return False

    @staticmethod
    def sort(
        data: List[Dict],
        sort_by: str,
        order: str = "asc",
        limit: Optional[int] = None
    ) -> List[Dict]:
        """
        Sort data by a field.

        Args:
            data: List of records to sort
            sort_by: Field name to sort by (supports dot notation for nested fields)
            order: Sort order ('asc' or 'desc')
            limit: Maximum number of results to return

        Returns:
            Sorted data
        """
        try:
            def get_sort_key(record: Dict) -> Any:
                """Extract sort key from record."""
                field_parts = sort_by.split(".")
                current = record

                for part in field_parts:
                    if isinstance(current, dict) and part in current:
                        current = current[part]
                    else:
                        return None

                return current

            # Sort the data
            reverse = (order.lower() == "desc")
            sorted_data = sorted(
                data,
                key=get_sort_key,
                reverse=reverse
            )

            # Apply limit if specified
            if limit:
                sorted_data = sorted_data[:limit]

            return sorted_data

        except Exception as e:
            raise TransformationError(f"Sorting failed: {str(e)}")

    @staticmethod
    def query(
        data: List[Dict],
        conditions: List[Dict[str, Any]],
        sort_by: Optional[str] = None,
        sort_order: str = "asc",
        limit: Optional[int] = None,
        offset: int = 0
    ) -> Dict[str, Any]:
        """
        Perform a complex query with filtering, sorting, and pagination.

        Args:
            data: List of records
            conditions: Filter conditions
            sort_by: Field to sort by
            sort_order: Sort order
            limit: Maximum results
            offset: Results to skip

        Returns:
            Query results with metadata
        """
        try:
            # Filter
            filtered = DataFilter.filter(data, conditions)

            # Sort
            if sort_by:
                filtered = DataFilter.sort(filtered, sort_by, sort_order)

            # Get total count before pagination
            total_count = len(filtered)

            # Paginate
            if offset:
                filtered = filtered[offset:]
            if limit:
                filtered = filtered[:limit]

            return {
                "data": filtered,
                "total": total_count,
                "limit": limit,
                "offset": offset,
                "count": len(filtered)
            }

        except Exception as e:
            raise TransformationError(f"Query failed: {str(e)}")

    @staticmethod
    def distinct(data: List[Dict], field: str) -> List[Any]:
        """
        Get distinct values for a field.

        Args:
            data: List of records
            field: Field name to get distinct values for

        Returns:
            List of distinct values
        """
        try:
            values = set()

            for record in data:
                if field in record:
                    value = record[field]
                    # Only add hashable types
                    try:
                        values.add(value)
                    except TypeError:
                        # For unhashable types like lists/dicts, convert to string
                        values.add(str(value))

            return sorted(list(values))

        except Exception as e:
            raise TransformationError(f"Distinct failed: {str(e)}")

    @staticmethod
    def group_by(data: List[Dict], field: str) -> Dict[Any, List[Dict]]:
        """
        Group records by a field value.

        Args:
            data: List of records
            field: Field to group by

        Returns:
            Dictionary of grouped records
        """
        try:
            groups = {}

            for record in data:
                if field in record:
                    key = record[field]

                    # Handle unhashable types
                    if isinstance(key, (list, dict)):
                        key = str(key)

                    if key not in groups:
                        groups[key] = []

                    groups[key].append(record)

            return groups

        except Exception as e:
            raise TransformationError(f"Group by failed: {str(e)}")
