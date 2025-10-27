# DataConverter API Examples

This directory contains example files and usage patterns for the DataConverter API.

## Sample Data Files

- `sample_data.csv` - Sample CSV data
- `sample_data.json` - Sample JSON data
- `schema_example.json` - Example JSON schema for validation

## Python Examples

### Basic Format Conversion

```python
import requests

# Convert CSV to JSON
with open('examples/sample_data.csv', 'r') as f:
    csv_data = f.read()

response = requests.post('http://localhost:8000/convert', json={
    'data': csv_data,
    'source_format': 'csv',
    'target_format': 'json',
    'options': {'indent': 2}
})

print(response.json())
```

### Data Validation

```python
import requests
import json

# Load sample data and schema
with open('examples/sample_data.json', 'r') as f:
    data = f.read()

with open('examples/schema_example.json', 'r') as f:
    schema = json.load(f)

# Validate data
response = requests.post('http://localhost:8000/validate', json={
    'data': data,
    'data_format': 'json',
    'schema': schema
})

result = response.json()
if result['data']['valid']:
    print("Data is valid!")
else:
    print("Validation errors:", result['data']['errors'])
```

### Data Normalization

```python
import requests

messy_data = '''[
    {"name": "  JOHN DOE  ", "age": "30", "date": "12/25/2023"},
    {"name": "jane smith", "age": "25", "date": "2023-01-15"}
]'''

response = requests.post('http://localhost:8000/normalize', json={
    'data': messy_data,
    'data_format': 'json',
    'trim_whitespace': True,
    'standardize_dates': True,
    'convert_types': True,
    'fix_casing': 'title'
})

print(response.json())
```

### Flatten Nested Data

```python
import requests

nested_data = '''{
    "user": {
        "name": "John Doe",
        "contact": {
            "email": "john@example.com",
            "phone": "555-0100"
        },
        "address": {
            "city": "New York",
            "state": "NY"
        }
    }
}'''

response = requests.post('http://localhost:8000/flatten', json={
    'data': nested_data,
    'data_format': 'json',
    'separator': '.'
})

print(response.json())
# Result: {"user.name": "John Doe", "user.contact.email": "john@example.com", ...}
```

### Field Mapping

```python
import requests

data = '''[
    {"user_id": 1, "full_name": "John Doe", "user_email": "john@example.com"},
    {"user_id": 2, "full_name": "Jane Smith", "user_email": "jane@example.com"}
]'''

response = requests.post('http://localhost:8000/map-fields', json={
    'data': data,
    'data_format': 'json',
    'mapping': {
        'user_id': 'id',
        'full_name': 'name',
        'user_email': 'email'
    },
    'drop_unmapped': False
})

print(response.json())
```

### Filtering Data

```python
import requests

data = '''[
    {"name": "John", "age": 30, "department": "Engineering"},
    {"name": "Jane", "age": 25, "department": "Marketing"},
    {"name": "Bob", "age": 35, "department": "Engineering"}
]'''

# Filter for Engineering department members over 28
response = requests.post('http://localhost:8000/filter', json={
    'data': data,
    'data_format': 'json',
    'conditions': [
        {'field': 'department', 'operator': 'eq', 'value': 'Engineering'},
        {'field': 'age', 'operator': 'gt', 'value': 28}
    ]
})

print(response.json())
```

### Sorting Data

```python
import requests

data = '''[
    {"name": "John", "age": 30},
    {"name": "Jane", "age": 25},
    {"name": "Bob", "age": 35}
]'''

response = requests.post('http://localhost:8000/sort', json={
    'data': data,
    'data_format': 'json',
    'sort_by': 'age',
    'order': 'desc'
})

print(response.json())
```

### Merge Datasets

```python
import requests

dataset1 = '''[
    {"id": 1, "name": "John"},
    {"id": 2, "name": "Jane"}
]'''

dataset2 = '''[
    {"id": 1, "email": "john@example.com"},
    {"id": 2, "email": "jane@example.com"}
]'''

response = requests.post('http://localhost:8000/merge', json={
    'datasets': [dataset1, dataset2],
    'data_format': 'json',
    'merge_key': 'id'
})

print(response.json())
```

### Deduplicate Data

```python
import requests

data = '''[
    {"id": 1, "name": "John", "email": "john@example.com"},
    {"id": 2, "name": "Jane", "email": "jane@example.com"},
    {"id": 1, "name": "John", "email": "john@example.com"}
]'''

response = requests.post('http://localhost:8000/deduplicate', json={
    'data': data,
    'data_format': 'json',
    'keys': ['id']
})

print(response.json())
```

### Generate Sample Data

```python
import requests

schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "email": {"type": "string", "format": "email"},
        "age": {"type": "integer", "minimum": 18, "maximum": 80},
        "created_at": {"type": "string", "format": "date-time"}
    }
}

response = requests.post('http://localhost:8000/generate-sample', json={
    'schema': schema,
    'count': 10,
    'output_format': 'json'
})

print(response.json())
```

## cURL Examples

### Convert JSON to YAML

```bash
curl -X POST "http://localhost:8000/convert" \
  -H "Content-Type: application/json" \
  -d '{
    "data": "{\"name\": \"John\", \"age\": 30}",
    "source_format": "json",
    "target_format": "yaml"
  }'
```

### Generate Schema from Sample Data

```bash
curl -X POST "http://localhost:8000/generate-schema?data_format=json" \
  -H "Content-Type: application/json" \
  -d '{
    "data_format": "json",
    "sample_data": "{\"name\": \"John\", \"age\": 30, \"email\": \"john@example.com\"}"
  }'
```

## JavaScript/Node.js Examples

### Using Fetch API

```javascript
// Convert CSV to JSON
const csvData = `name,age,email
John,30,john@example.com
Jane,25,jane@example.com`;

fetch('http://localhost:8000/convert', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    data: csvData,
    source_format: 'csv',
    target_format: 'json',
    options: { indent: 2 }
  })
})
  .then(response => response.json())
  .then(data => console.log(data));
```

### Using Axios

```javascript
const axios = require('axios');

// Normalize data
axios.post('http://localhost:8000/normalize', {
  data: '[{"name": "  JOHN  ", "age": "30"}]',
  data_format: 'json',
  trim_whitespace: true,
  convert_types: true,
  fix_casing: 'title'
})
  .then(response => console.log(response.data))
  .catch(error => console.error(error));
```

## Common Use Cases

### ETL Pipeline

```python
# Extract from CSV, Transform, Load as JSON
import requests

# Step 1: Load CSV data
with open('input.csv', 'r') as f:
    csv_data = f.read()

# Step 2: Convert to JSON
response = requests.post('http://localhost:8000/convert', json={
    'data': csv_data,
    'source_format': 'csv',
    'target_format': 'json'
})
json_data = response.json()['data']

# Step 3: Normalize
response = requests.post('http://localhost:8000/normalize', json={
    'data': json_data,
    'data_format': 'json',
    'trim_whitespace': True,
    'convert_types': True
})
normalized_data = response.json()['data']

# Step 4: Filter
response = requests.post('http://localhost:8000/filter', json={
    'data': normalized_data,
    'data_format': 'json',
    'conditions': [{'field': 'age', 'operator': 'ge', 'value': 18}]
})
filtered_data = response.json()['data']

# Step 5: Save result
with open('output.json', 'w') as f:
    f.write(filtered_data)
```

### API Integration

```python
# Fetch data from one API, transform, send to another
import requests

# Fetch from external API
external_data = requests.get('https://api.example.com/users').json()

# Flatten nested structure
response = requests.post('http://localhost:8000/flatten', json={
    'data': json.dumps(external_data),
    'data_format': 'json',
    'separator': '_'
})

# Map fields to target schema
response = requests.post('http://localhost:8000/map-fields', json={
    'data': response.json()['data'],
    'data_format': 'json',
    'mapping': {
        'user_name': 'name',
        'user_email': 'email'
    }
})

# Convert to CSV for upload
response = requests.post('http://localhost:8000/convert', json={
    'data': response.json()['data'],
    'source_format': 'json',
    'target_format': 'csv'
})

csv_output = response.json()['data']
```

## Error Handling

```python
import requests

try:
    response = requests.post('http://localhost:8000/convert', json={
        'data': 'invalid data',
        'source_format': 'json',
        'target_format': 'csv'
    })

    if response.status_code == 200:
        result = response.json()
        if result['success']:
            print("Success:", result['data'])
        else:
            print("Error:", result['error'])
    else:
        print("HTTP Error:", response.status_code)

except requests.exceptions.RequestException as e:
    print("Request failed:", e)
```
