"""Data transformation utilities for flattening, nesting, and field mapping."""

from typing import Any, Dict, List, Union
from ..exceptions import TransformationError


class DataTransformer:
    """Handles data transformation operations."""

    @staticmethod
    def flatten(data: Union[Dict, List], separator: str = ".") -> Union[Dict, List]:
        """
        Flatten nested data structures.

        Args:
            data: Nested data to flatten
            separator: Separator for nested keys

        Returns:
            Flattened data
        """
        try:
            if isinstance(data, list):
                return [DataTransformer._flatten_dict({}, item, "", separator) for item in data]
            else:
                return DataTransformer._flatten_dict({}, data, "", separator)
        except Exception as e:
            raise TransformationError(f"Flattening failed: {str(e)}")

    @staticmethod
    def _flatten_dict(result: Dict, data: Any, prefix: str, separator: str) -> Dict:
        """Recursively flatten a dictionary."""
        if isinstance(data, dict):
            for key, value in data.items():
                new_key = f"{prefix}{separator}{key}" if prefix else key
                DataTransformer._flatten_dict(result, value, new_key, separator)
        elif isinstance(data, list):
            for i, item in enumerate(data):
                new_key = f"{prefix}[{i}]"
                DataTransformer._flatten_dict(result, item, new_key, separator)
        else:
            result[prefix] = data

        return result

    @staticmethod
    def nest(data: Union[Dict, List], separator: str = ".") -> Union[Dict, List]:
        """
        Nest flat data structures.

        Args:
            data: Flat data to nest
            separator: Separator for nested keys

        Returns:
            Nested data
        """
        try:
            if isinstance(data, list):
                return [DataTransformer._nest_dict(item, separator) for item in data]
            else:
                return DataTransformer._nest_dict(data, separator)
        except Exception as e:
            raise TransformationError(f"Nesting failed: {str(e)}")

    @staticmethod
    def _nest_dict(flat_dict: Dict, separator: str) -> Dict:
        """Convert flat dictionary to nested dictionary."""
        result = {}

        for key, value in flat_dict.items():
            parts = key.split(separator)
            current = result

            for i, part in enumerate(parts[:-1]):
                # Handle array notation [0], [1], etc.
                if '[' in part and ']' in part:
                    array_key = part.split('[')[0]
                    array_index = int(part.split('[')[1].split(']')[0])

                    if array_key not in current:
                        current[array_key] = []

                    # Extend list if necessary
                    while len(current[array_key]) <= array_index:
                        current[array_key].append({})

                    current = current[array_key][array_index]
                else:
                    if part not in current:
                        current[part] = {}
                    current = current[part]

            # Set the final value
            final_key = parts[-1]
            if '[' in final_key and ']' in final_key:
                array_key = final_key.split('[')[0]
                array_index = int(final_key.split('[')[1].split(']')[0])

                if array_key not in current:
                    current[array_key] = []

                while len(current[array_key]) <= array_index:
                    current[array_key].append(None)

                current[array_key][array_index] = value
            else:
                current[final_key] = value

        return result

    @staticmethod
    def map_fields(
        data: Union[Dict, List],
        mapping: Dict[str, str],
        drop_unmapped: bool = False
    ) -> Union[Dict, List]:
        """
        Map field names according to a mapping dictionary.

        Args:
            data: Data with fields to map
            mapping: Dictionary of old_name: new_name
            drop_unmapped: If True, drop fields not in mapping

        Returns:
            Data with mapped field names
        """
        try:
            if isinstance(data, list):
                return [DataTransformer._map_dict_fields(item, mapping, drop_unmapped) for item in data]
            else:
                return DataTransformer._map_dict_fields(data, mapping, drop_unmapped)
        except Exception as e:
            raise TransformationError(f"Field mapping failed: {str(e)}")

    @staticmethod
    def _map_dict_fields(item: Dict, mapping: Dict[str, str], drop_unmapped: bool) -> Dict:
        """Map fields in a single dictionary."""
        result = {}

        for key, value in item.items():
            # Recursively handle nested dictionaries
            if isinstance(value, dict):
                value = DataTransformer._map_dict_fields(value, mapping, drop_unmapped)
            elif isinstance(value, list):
                value = [
                    DataTransformer._map_dict_fields(v, mapping, drop_unmapped)
                    if isinstance(v, dict) else v
                    for v in value
                ]

            # Apply mapping
            if key in mapping:
                new_key = mapping[key]
                result[new_key] = value
            elif not drop_unmapped:
                result[key] = value

        return result

    @staticmethod
    def pivot(data: List[Dict], index: str, columns: str, values: str) -> Dict:
        """
        Pivot data from long to wide format.

        Args:
            data: List of records
            index: Column to use as index
            columns: Column to pivot on
            values: Column to use for values

        Returns:
            Pivoted data
        """
        try:
            result = {}

            for record in data:
                if index not in record or columns not in record or values not in record:
                    continue

                idx_val = record[index]
                col_val = record[columns]
                val = record[values]

                if idx_val not in result:
                    result[idx_val] = {}

                result[idx_val][col_val] = val

            return result
        except Exception as e:
            raise TransformationError(f"Pivot failed: {str(e)}")

    @staticmethod
    def unpivot(data: Dict, index_name: str = "index", column_name: str = "variable", value_name: str = "value") -> List[Dict]:
        """
        Unpivot data from wide to long format.

        Args:
            data: Dictionary in wide format
            index_name: Name for index column
            column_name: Name for column variable
            value_name: Name for value column

        Returns:
            Unpivoted data as list of records
        """
        try:
            result = []

            for idx, columns in data.items():
                if isinstance(columns, dict):
                    for col, val in columns.items():
                        result.append({
                            index_name: idx,
                            column_name: col,
                            value_name: val
                        })
                else:
                    result.append({
                        index_name: idx,
                        value_name: columns
                    })

            return result
        except Exception as e:
            raise TransformationError(f"Unpivot failed: {str(e)}")
