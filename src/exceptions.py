"""Custom exceptions for DataConverter."""


class DataConverterException(Exception):
    """Base exception for DataConverter."""
    pass


class ConversionError(DataConverterException):
    """Raised when format conversion fails."""
    pass


class ValidationError(DataConverterException):
    """Raised when data validation fails."""
    pass


class NormalizationError(DataConverterException):
    """Raised when data normalization fails."""
    pass


class TransformationError(DataConverterException):
    """Raised when data transformation fails."""
    pass


class UnsupportedFormatError(DataConverterException):
    """Raised when an unsupported format is requested."""
    pass
