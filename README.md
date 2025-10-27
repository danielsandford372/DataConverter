# DataConverter API

> Part of the **LabKit Tech Stack**

A comprehensive REST API for data transformation, validation, and normalization across multiple formats.

## Overview

DataConverter provides a complete suite of data processing capabilities through a simple REST API. Whether you need to convert between formats, validate data structures, normalize messy data, or perform complex transformations, DataConverter has you covered.

## Features

### Format Conversion
Convert seamlessly between multiple data formats:
- CSV ↔ JSON ↔ XML ↔ YAML
- Customizable conversion options (delimiters, indentation, root elements)
- Intelligent type detection and preservation

### Structure Validation
- Validate data against JSON schemas
- Auto-generate schemas from sample data
- Detailed validation error reporting
- Support for JSON Schema Draft 7

### Data Normalization
Clean and standardize your data:
- Trim whitespace
- Standardize date formats to ISO 8601
- Automatic type conversion (strings to numbers, booleans, etc.)
- Consistent null value handling
- Case normalization (upper, lower, title)

### Data Transformation

#### Flattening & Nesting
- Flatten nested JSON structures to tabular format
- Nest flat data into hierarchical structures
- Configurable key separators
- Array handling with bracket notation

#### Field Mapping
- Rename fields using mapping dictionaries
- Drop unmapped fields optionally
- Recursive mapping for nested structures

### Filtering & Sorting
- Filter records with flexible conditions
- Multiple operators: eq, ne, lt, le, gt, ge, contains, startswith, endswith, in
- Nested field access with dot notation
- Sort by any field (ascending/descending)
- Pagination support (limit, offset)
- Complex queries combining filter, sort, and pagination

### Additional Utilities

#### Data Merging
- Concatenate multiple datasets
- Join datasets on keys (like SQL inner join)
- Handle multiple data sources

#### Data Splitting
- Split large datasets into manageable chunks
- Configurable chunk sizes

#### Deduplication
- Remove duplicate records
- Specify deduplication keys
- Full-record or field-based comparison

#### Sample Data Generation
- Generate realistic sample data from schemas
- Support for common formats (email, date, UUID)
- Configurable record counts
- Random but sensible data

## Quick Start

### Using Docker (Recommended)

```bash
# Build and run with Docker Compose
docker-compose up -d

# API available at http://localhost:8000
```

### Local Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run the API
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## API Documentation

Once running, access the interactive documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Usage Examples

### Format Conversion

Convert CSV to JSON:

```bash
curl -X POST "http://localhost:8000/convert" \
  -H "Content-Type: application/json" \
  -d '{
    "data": "name,age,email\nJohn Doe,30,john@example.com\nJane Smith,25,jane@example.com",
    "source_format": "csv",
    "target_format": "json",
    "options": {"indent": 2}
  }'
```

### Data Validation

Validate JSON against a schema:

```bash
curl -X POST "http://localhost:8000/validate" \
  -H "Content-Type: application/json" \
  -d '{
    "data": "{\"name\": \"John\", \"age\": 30}",
    "data_format": "json",
    "schema": {
      "type": "object",
      "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer", "minimum": 0}
      },
      "required": ["name", "age"]
    }
  }'
```

### Data Normalization

Clean and normalize data:

```bash
curl -X POST "http://localhost:8000/normalize" \
  -H "Content-Type: application/json" \
  -d '{
    "data": "[{\"name\": \"  JOHN DOE  \", \"age\": \"30\", \"date\": \"12/25/2023\"}]",
    "data_format": "json",
    "trim_whitespace": true,
    "standardize_dates": true,
    "convert_types": true,
    "fix_casing": "title"
  }'
```

### Flatten Nested Data

Convert nested JSON to flat structure:

```bash
curl -X POST "http://localhost:8000/flatten" \
  -H "Content-Type: application/json" \
  -d '{
    "data": "{\"user\": {\"name\": \"John\", \"address\": {\"city\": \"NYC\"}}}",
    "data_format": "json",
    "separator": "."
  }'
```

### Filter Data

Filter records with conditions:

```bash
curl -X POST "http://localhost:8000/filter" \
  -H "Content-Type: application/json" \
  -d '{
    "data": "[{\"name\": \"John\", \"age\": 30}, {\"name\": \"Jane\", \"age\": 25}]",
    "data_format": "json",
    "conditions": [
      {"field": "age", "operator": "gt", "value": 26}
    ],
    "limit": 10
  }'
```

### Generate Sample Data

Create sample data from a schema:

```bash
curl -X POST "http://localhost:8000/generate-sample" \
  -H "Content-Type: application/json" \
  -d '{
    "schema": {
      "type": "object",
      "properties": {
        "name": {"type": "string"},
        "email": {"type": "string", "format": "email"},
        "age": {"type": "integer", "minimum": 18, "maximum": 80}
      }
    },
    "count": 5,
    "output_format": "json"
  }'
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/health` | GET | Health check |
| `/convert` | POST | Format conversion |
| `/validate` | POST | Schema validation |
| `/generate-schema` | POST | Generate schema from sample |
| `/normalize` | POST | Data normalization |
| `/flatten` | POST | Flatten nested data |
| `/nest` | POST | Nest flat data |
| `/map-fields` | POST | Field mapping |
| `/filter` | POST | Filter records |
| `/sort` | POST | Sort records |
| `/merge` | POST | Merge datasets |
| `/deduplicate` | POST | Remove duplicates |
| `/generate-sample` | POST | Generate sample data |

## Supported Formats

- **CSV**: Comma-separated values with header support
- **JSON**: JavaScript Object Notation
- **XML**: Extensible Markup Language
- **YAML**: YAML Ain't Markup Language

## Technology Stack

- **Framework**: FastAPI (Python 3.11+)
- **Data Processing**: Pandas, NumPy
- **Format Support**: PyYAML, xmltodict, openpyxl
- **Validation**: jsonschema
- **Containerization**: Docker

## Project Structure

```
DataConverter/
├── src/
│   ├── main.py              # FastAPI application
│   ├── models.py            # Pydantic models
│   ├── exceptions.py        # Custom exceptions
│   ├── converters/          # Format conversion
│   ├── validators/          # Schema validation
│   ├── normalizers/         # Data normalization
│   ├── transformers/        # Data transformation
│   ├── filters/             # Filtering & sorting
│   └── utilities/           # Additional utilities
├── tests/                   # Test suite
├── examples/                # Usage examples
├── requirements.txt         # Python dependencies
├── Dockerfile              # Docker configuration
├── docker-compose.yml      # Docker Compose setup
└── README.md               # This file
```

## Part of LabKit

DataConverter is a core component of the **LabKit Tech Stack**, providing essential data processing capabilities for the entire ecosystem.

## Error Handling

All endpoints return consistent error responses:

```json
{
  "success": false,
  "error": "Error message",
  "message": "Operation failed"
}
```

HTTP Status Codes:
- `200`: Success
- `400`: Bad Request (invalid input)
- `500`: Internal Server Error

## Performance Considerations

- Supports large datasets (memory permitting)
- Streaming support for very large files (coming soon)
- Efficient in-memory processing
- Optimized format converters

## Security

- Input validation on all endpoints
- Safe schema validation
- No arbitrary code execution
- CORS support configurable

## Contributing

This project is part of the LabKit ecosystem. For contributions, please follow LabKit contribution guidelines.

## License

Part of the LabKit Tech Stack.

## Support

For issues, feature requests, or questions about DataConverter, please contact the LabKit team.

---

**DataConverter** - Transforming data, powering LabKit
