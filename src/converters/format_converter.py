"""Core format conversion functionality."""

import json
import csv
import yaml
import xmltodict
import io
from typing import Any, Dict, List, Union
from ..exceptions import ConversionError, UnsupportedFormatError


class FormatConverter:
    """Handles conversion between different data formats."""

    @staticmethod
    def convert(data: str, source_format: str, target_format: str, options: Dict[str, Any] = None) -> str:
        """
        Convert data from source format to target format.

        Args:
            data: Input data as string
            source_format: Source data format (csv, json, xml, yaml)
            target_format: Target data format (csv, json, xml, yaml)
            options: Optional conversion parameters

        Returns:
            Converted data as string
        """
        options = options or {}

        try:
            # Parse source format
            parsed_data = FormatConverter._parse(data, source_format, options)

            # Convert to target format
            converted_data = FormatConverter._serialize(parsed_data, target_format, options)

            return converted_data
        except Exception as e:
            raise ConversionError(f"Failed to convert from {source_format} to {target_format}: {str(e)}")

    @staticmethod
    def _parse(data: str, format: str, options: Dict[str, Any]) -> Union[Dict, List]:
        """Parse data from string to Python object."""
        format = format.lower()

        if format == "json":
            return FormatConverter._parse_json(data)
        elif format == "csv":
            return FormatConverter._parse_csv(data, options)
        elif format == "xml":
            return FormatConverter._parse_xml(data, options)
        elif format == "yaml":
            return FormatConverter._parse_yaml(data)
        else:
            raise UnsupportedFormatError(f"Unsupported source format: {format}")

    @staticmethod
    def _serialize(data: Union[Dict, List], format: str, options: Dict[str, Any]) -> str:
        """Serialize Python object to string in specified format."""
        format = format.lower()

        if format == "json":
            return FormatConverter._serialize_json(data, options)
        elif format == "csv":
            return FormatConverter._serialize_csv(data, options)
        elif format == "xml":
            return FormatConverter._serialize_xml(data, options)
        elif format == "yaml":
            return FormatConverter._serialize_yaml(data)
        else:
            raise UnsupportedFormatError(f"Unsupported target format: {format}")

    @staticmethod
    def _parse_json(data: str) -> Union[Dict, List]:
        """Parse JSON string."""
        return json.loads(data)

    @staticmethod
    def _parse_csv(data: str, options: Dict[str, Any]) -> List[Dict]:
        """Parse CSV string."""
        delimiter = options.get("delimiter", ",")
        has_header = options.get("has_header", True)

        lines = data.strip().split('\n')
        if not lines:
            return []

        reader = csv.DictReader(io.StringIO(data), delimiter=delimiter) if has_header else None

        if has_header:
            return list(reader)
        else:
            # Without header, use generic column names
            reader = csv.reader(io.StringIO(data), delimiter=delimiter)
            rows = list(reader)
            return [
                {f"column_{i}": value for i, value in enumerate(row)}
                for row in rows
            ]

    @staticmethod
    def _parse_xml(data: str, options: Dict[str, Any]) -> Dict:
        """Parse XML string."""
        return xmltodict.parse(data)

    @staticmethod
    def _parse_yaml(data: str) -> Union[Dict, List]:
        """Parse YAML string."""
        return yaml.safe_load(data)

    @staticmethod
    def _serialize_json(data: Union[Dict, List], options: Dict[str, Any]) -> str:
        """Serialize to JSON string."""
        indent = options.get("indent", 2)
        return json.dumps(data, indent=indent, ensure_ascii=False)

    @staticmethod
    def _serialize_csv(data: Union[Dict, List], options: Dict[str, Any]) -> str:
        """Serialize to CSV string."""
        delimiter = options.get("delimiter", ",")

        # Ensure data is a list
        if isinstance(data, dict):
            # If it's a dict with a key that contains a list, use that
            for value in data.values():
                if isinstance(value, list):
                    data = value
                    break
            else:
                # Otherwise wrap the dict in a list
                data = [data]

        if not data:
            return ""

        # Get all unique keys across all records
        all_keys = set()
        for record in data:
            if isinstance(record, dict):
                all_keys.update(record.keys())

        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=sorted(all_keys), delimiter=delimiter)
        writer.writeheader()
        writer.writerows(data)

        return output.getvalue()

    @staticmethod
    def _serialize_xml(data: Union[Dict, List], options: Dict[str, Any]) -> str:
        """Serialize to XML string."""
        root_name = options.get("root", "root")
        item_name = options.get("item", "item")

        # Wrap list data in a root element
        if isinstance(data, list):
            xml_data = {root_name: {item_name: data}}
        else:
            xml_data = {root_name: data}

        return xmltodict.unparse(xml_data, pretty=True)

    @staticmethod
    def _serialize_yaml(data: Union[Dict, List]) -> str:
        """Serialize to YAML string."""
        return yaml.dump(data, default_flow_style=False, allow_unicode=True)
