"""Schema-based data validation."""

import jsonschema
from typing import Dict, List, Any, Union
from ..exceptions import ValidationError as DataValidationError


class SchemaValidator:
    """Validates data against JSON schemas."""

    @staticmethod
    def validate(data: Union[Dict, List], schema: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate data against a JSON schema.

        Args:
            data: Data to validate
            schema: JSON schema

        Returns:
            Validation result with details

        Raises:
            DataValidationError: If validation fails
        """
        try:
            # Create validator
            validator = jsonschema.Draft7Validator(schema)

            # Collect all errors
            errors = list(validator.iter_errors(data))

            if errors:
                error_messages = [
                    {
                        "path": ".".join(str(p) for p in error.path),
                        "message": error.message,
                        "validator": error.validator,
                        "value": error.instance
                    }
                    for error in errors
                ]

                return {
                    "valid": False,
                    "errors": error_messages,
                    "error_count": len(errors)
                }
            else:
                return {
                    "valid": True,
                    "message": "Data is valid according to schema"
                }

        except jsonschema.exceptions.SchemaError as e:
            raise DataValidationError(f"Invalid schema: {str(e)}")
        except Exception as e:
            raise DataValidationError(f"Validation error: {str(e)}")

    @staticmethod
    def validate_strict(data: Union[Dict, List], schema: Dict[str, Any]) -> bool:
        """
        Strictly validate data against schema, raising exception on failure.

        Args:
            data: Data to validate
            schema: JSON schema

        Returns:
            True if valid

        Raises:
            DataValidationError: If validation fails
        """
        result = SchemaValidator.validate(data, schema)

        if not result["valid"]:
            error_details = "\n".join([
                f"  - {err['path']}: {err['message']}"
                for err in result["errors"]
            ])
            raise DataValidationError(
                f"Data validation failed:\n{error_details}"
            )

        return True

    @staticmethod
    def create_schema_from_sample(sample_data: Union[Dict, List]) -> Dict[str, Any]:
        """
        Generate a basic JSON schema from sample data.

        Args:
            sample_data: Sample data to analyze

        Returns:
            Generated JSON schema
        """
        def infer_type(value: Any) -> str:
            """Infer JSON schema type from Python value."""
            if value is None:
                return "null"
            elif isinstance(value, bool):
                return "boolean"
            elif isinstance(value, int):
                return "integer"
            elif isinstance(value, float):
                return "number"
            elif isinstance(value, str):
                return "string"
            elif isinstance(value, list):
                return "array"
            elif isinstance(value, dict):
                return "object"
            else:
                return "string"

        def build_schema(data: Any) -> Dict[str, Any]:
            """Recursively build schema from data."""
            data_type = infer_type(data)

            if data_type == "object":
                properties = {}
                required = []

                for key, value in data.items():
                    properties[key] = build_schema(value)
                    required.append(key)

                return {
                    "type": "object",
                    "properties": properties,
                    "required": required
                }

            elif data_type == "array":
                if data:
                    # Use first item to infer array item schema
                    items_schema = build_schema(data[0])
                else:
                    items_schema = {}

                return {
                    "type": "array",
                    "items": items_schema
                }

            else:
                return {"type": data_type}

        schema = build_schema(sample_data)
        schema["$schema"] = "http://json-schema.org/draft-07/schema#"

        return schema
