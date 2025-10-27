# Contributing to DataConverter

Thank you for your interest in contributing to DataConverter, part of the LabKit Tech Stack!

## Development Setup

### Prerequisites

- Python 3.11 or higher
- Docker and Docker Compose (for containerized development)
- Git

### Getting Started

1. Clone the repository:
```bash
git clone <repository-url>
cd DataConverter
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run tests:
```bash
pytest
```

5. Start the development server:
```bash
uvicorn src.main:app --reload
```

## Project Structure

```
DataConverter/
├── src/                    # Source code
│   ├── converters/        # Format conversion modules
│   ├── validators/        # Schema validation
│   ├── normalizers/       # Data normalization
│   ├── transformers/      # Data transformation
│   ├── filters/           # Filtering and sorting
│   ├── utilities/         # Additional utilities
│   ├── models.py          # Pydantic models
│   ├── exceptions.py      # Custom exceptions
│   └── main.py            # FastAPI application
├── tests/                 # Test suite
├── examples/              # Usage examples
└── docs/                  # Documentation
```

## Coding Standards

### Python Style

- Follow PEP 8 guidelines
- Use type hints for function parameters and return values
- Write docstrings for all public functions and classes
- Maximum line length: 100 characters

### Documentation

- Update README.md for user-facing changes
- Add docstrings to all new functions and classes
- Update API documentation when adding new endpoints
- Include examples for new features

### Testing

- Write tests for all new features
- Maintain test coverage above 80%
- Run tests before submitting PR: `pytest`
- Test both success and error cases

## Making Changes

### Branch Naming

- Feature: `feature/short-description`
- Bug fix: `bugfix/short-description`
- Documentation: `docs/short-description`

### Commit Messages

Use clear, descriptive commit messages:

```
Add CSV to Parquet conversion support

- Implement ParquetConverter class
- Add tests for parquet conversion
- Update documentation with parquet examples
```

### Pull Request Process

1. Create a new branch from `main`
2. Make your changes
3. Write/update tests
4. Update documentation
5. Run tests: `pytest`
6. Commit your changes
7. Push to your fork
8. Create a pull request

### Pull Request Checklist

- [ ] Tests pass locally
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] Code follows project style guidelines
- [ ] No breaking changes (or clearly documented)
- [ ] Examples updated if needed

## Adding New Features

### Adding a New Format

1. Update `src/models.py` to add the new format to `DataFormat` enum
2. Implement parser and serializer in `src/converters/format_converter.py`
3. Add tests in `tests/test_converters.py`
4. Update documentation

### Adding a New Endpoint

1. Define request/response models in `src/models.py`
2. Implement endpoint in `src/main.py`
3. Add business logic in appropriate module
4. Write tests in `tests/test_api.py`
5. Update API documentation

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_converters.py

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test
pytest tests/test_converters.py::TestFormatConverter::test_json_to_csv
```

### Writing Tests

```python
def test_new_feature():
    """Test description."""
    # Arrange
    input_data = {...}

    # Act
    result = function_under_test(input_data)

    # Assert
    assert result == expected_output
```

## Code Review

All submissions require review. We use GitHub pull requests for this purpose.

### Review Criteria

- Code quality and style
- Test coverage
- Documentation completeness
- Performance considerations
- Security implications

## Reporting Issues

### Bug Reports

Include:
- Description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details (OS, Python version, etc.)

### Feature Requests

Include:
- Clear description of the feature
- Use case / motivation
- Proposed API or interface
- Examples of usage

## Questions?

For questions about contributing, please reach out to the LabKit team.

## License

By contributing to DataConverter, you agree that your contributions will be part of the LabKit Tech Stack.

---

Thank you for contributing to DataConverter!
