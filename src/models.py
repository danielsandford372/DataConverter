"""Pydantic models for API requests and responses."""

from typing import Optional, Dict, List, Any
from pydantic import BaseModel, Field
from enum import Enum


class DataFormat(str, Enum):
    """Supported data formats."""
    CSV = "csv"
    JSON = "json"
    XML = "xml"
    YAML = "yaml"


class SortOrder(str, Enum):
    """Sort order options."""
    ASC = "asc"
    DESC = "desc"


class ConversionRequest(BaseModel):
    """Request model for format conversion."""
    data: str = Field(..., description="Input data as string")
    source_format: DataFormat = Field(..., description="Source data format")
    target_format: DataFormat = Field(..., description="Target data format")
    options: Optional[Dict[str, Any]] = Field(default=None, description="Conversion options")


class ValidationRequest(BaseModel):
    """Request model for data validation."""
    data: str = Field(..., description="Data to validate")
    data_format: DataFormat = Field(..., description="Data format")
    schema: Dict[str, Any] = Field(..., description="JSON schema for validation")


class NormalizationRequest(BaseModel):
    """Request model for data normalization."""
    data: str = Field(..., description="Data to normalize")
    data_format: DataFormat = Field(..., description="Data format")
    trim_whitespace: bool = Field(default=True, description="Trim whitespace from strings")
    standardize_dates: bool = Field(default=True, description="Standardize date formats")
    convert_types: bool = Field(default=True, description="Convert data types")
    handle_nulls: bool = Field(default=True, description="Handle null values consistently")
    fix_casing: Optional[str] = Field(default=None, description="Fix casing: 'lower', 'upper', 'title'")


class FlattenRequest(BaseModel):
    """Request model for flattening nested data."""
    data: str = Field(..., description="Nested data to flatten")
    data_format: DataFormat = Field(..., description="Data format")
    separator: str = Field(default=".", description="Separator for nested keys")


class NestRequest(BaseModel):
    """Request model for nesting flat data."""
    data: str = Field(..., description="Flat data to nest")
    data_format: DataFormat = Field(..., description="Data format")
    separator: str = Field(default=".", description="Separator for nested keys")


class FieldMappingRequest(BaseModel):
    """Request model for field mapping."""
    data: str = Field(..., description="Data to map")
    data_format: DataFormat = Field(..., description="Data format")
    mapping: Dict[str, str] = Field(..., description="Field mapping (old_name: new_name)")
    drop_unmapped: bool = Field(default=False, description="Drop fields not in mapping")


class FilterRequest(BaseModel):
    """Request model for filtering data."""
    data: str = Field(..., description="Data to filter")
    data_format: DataFormat = Field(..., description="Data format")
    conditions: List[Dict[str, Any]] = Field(..., description="Filter conditions")
    limit: Optional[int] = Field(default=None, description="Limit results")
    offset: Optional[int] = Field(default=0, description="Offset for pagination")


class SortRequest(BaseModel):
    """Request model for sorting data."""
    data: str = Field(..., description="Data to sort")
    data_format: DataFormat = Field(..., description="Data format")
    sort_by: str = Field(..., description="Field to sort by")
    order: SortOrder = Field(default=SortOrder.ASC, description="Sort order")


class MergeRequest(BaseModel):
    """Request model for merging datasets."""
    datasets: List[str] = Field(..., description="List of datasets to merge")
    data_format: DataFormat = Field(..., description="Data format")
    merge_key: Optional[str] = Field(default=None, description="Key to merge on")


class DeduplicateRequest(BaseModel):
    """Request model for deduplicating data."""
    data: str = Field(..., description="Data to deduplicate")
    data_format: DataFormat = Field(..., description="Data format")
    keys: Optional[List[str]] = Field(default=None, description="Keys to use for deduplication")


class SampleDataRequest(BaseModel):
    """Request model for generating sample data."""
    schema: Dict[str, Any] = Field(..., description="JSON schema for sample data")
    count: int = Field(default=10, description="Number of sample records to generate")
    output_format: DataFormat = Field(default=DataFormat.JSON, description="Output format")


class ApiResponse(BaseModel):
    """Standard API response model."""
    success: bool = Field(..., description="Whether the operation was successful")
    data: Optional[Any] = Field(default=None, description="Response data")
    message: Optional[str] = Field(default=None, description="Response message")
    error: Optional[str] = Field(default=None, description="Error message if failed")
