"""
DataConverter API - Part of the LabKit Tech Stack

Main FastAPI application providing comprehensive data transformation capabilities.
"""

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from typing import Dict, List, Any

from .models import (
    ConversionRequest, ValidationRequest, NormalizationRequest,
    FlattenRequest, NestRequest, FieldMappingRequest,
    FilterRequest, SortRequest, MergeRequest, DeduplicateRequest,
    SampleDataRequest, ApiResponse
)
from .converters import FormatConverter
from .validators import SchemaValidator
from .normalizers import DataNormalizer
from .transformers import DataTransformer
from .filters import DataFilter
from .utilities import DataUtilities
from .exceptions import (
    DataConverterException, ConversionError, ValidationError,
    NormalizationError, TransformationError
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="DataConverter API",
    description="Comprehensive data transformation and validation API - Part of the LabKit Tech Stack",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", response_model=ApiResponse)
async def root():
    """Root endpoint with API information."""
    return ApiResponse(
        success=True,
        data={
            "name": "DataConverter API",
            "version": "1.0.0",
            "description": "Data transformation and validation API",
            "tech_stack": "LabKit",
            "endpoints": {
                "conversion": "/convert",
                "validation": "/validate",
                "normalization": "/normalize",
                "transformation": {
                    "flatten": "/flatten",
                    "nest": "/nest",
                    "map_fields": "/map-fields"
                },
                "filtering": {
                    "filter": "/filter",
                    "sort": "/sort",
                    "query": "/query"
                },
                "utilities": {
                    "merge": "/merge",
                    "split": "/split",
                    "deduplicate": "/deduplicate",
                    "generate_sample": "/generate-sample"
                }
            }
        },
        message="Welcome to DataConverter API - Part of LabKit Tech Stack"
    )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "DataConverter", "tech_stack": "LabKit"}


# Format Conversion Endpoints
@app.post("/convert", response_model=ApiResponse)
async def convert_format(request: ConversionRequest):
    """
    Convert data between different formats (CSV, JSON, XML, YAML).
    """
    try:
        result = FormatConverter.convert(
            data=request.data,
            source_format=request.source_format,
            target_format=request.target_format,
            options=request.options or {}
        )

        return ApiResponse(
            success=True,
            data=result,
            message=f"Successfully converted from {request.source_format} to {request.target_format}"
        )

    except ConversionError as e:
        logger.error(f"Conversion error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in conversion: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


# Validation Endpoints
@app.post("/validate", response_model=ApiResponse)
async def validate_data(request: ValidationRequest):
    """
    Validate data against a JSON schema.
    """
    try:
        # Parse the data first
        parsed_data = FormatConverter._parse(request.data, request.data_format, {})

        # Validate
        result = SchemaValidator.validate(parsed_data, request.schema)

        return ApiResponse(
            success=True,
            data=result,
            message="Validation completed"
        )

    except ValidationError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in validation: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.post("/generate-schema", response_model=ApiResponse)
async def generate_schema(data_format: str, sample_data: str):
    """
    Generate a JSON schema from sample data.
    """
    try:
        # Parse the sample data
        parsed_data = FormatConverter._parse(sample_data, data_format, {})

        # Generate schema
        schema = SchemaValidator.create_schema_from_sample(parsed_data)

        return ApiResponse(
            success=True,
            data=schema,
            message="Schema generated successfully"
        )

    except Exception as e:
        logger.error(f"Schema generation error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


# Normalization Endpoints
@app.post("/normalize", response_model=ApiResponse)
async def normalize_data(request: NormalizationRequest):
    """
    Normalize and clean data.
    """
    try:
        # Parse the data
        parsed_data = FormatConverter._parse(request.data, request.data_format, {})

        # Normalize
        normalized = DataNormalizer.normalize(
            data=parsed_data,
            trim_whitespace=request.trim_whitespace,
            standardize_dates=request.standardize_dates,
            convert_types=request.convert_types,
            handle_nulls=request.handle_nulls,
            fix_casing=request.fix_casing
        )

        # Convert back to original format
        result = FormatConverter._serialize(normalized, request.data_format, {})

        return ApiResponse(
            success=True,
            data=result,
            message="Data normalized successfully"
        )

    except NormalizationError as e:
        logger.error(f"Normalization error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in normalization: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


# Transformation Endpoints
@app.post("/flatten", response_model=ApiResponse)
async def flatten_data(request: FlattenRequest):
    """
    Flatten nested data structures.
    """
    try:
        # Parse the data
        parsed_data = FormatConverter._parse(request.data, request.data_format, {})

        # Flatten
        flattened = DataTransformer.flatten(parsed_data, request.separator)

        # Convert back to format
        result = FormatConverter._serialize(flattened, request.data_format, {})

        return ApiResponse(
            success=True,
            data=result,
            message="Data flattened successfully"
        )

    except TransformationError as e:
        logger.error(f"Flattening error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in flattening: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.post("/nest", response_model=ApiResponse)
async def nest_data(request: NestRequest):
    """
    Nest flat data structures.
    """
    try:
        # Parse the data
        parsed_data = FormatConverter._parse(request.data, request.data_format, {})

        # Nest
        nested = DataTransformer.nest(parsed_data, request.separator)

        # Convert back to format
        result = FormatConverter._serialize(nested, request.data_format, {})

        return ApiResponse(
            success=True,
            data=result,
            message="Data nested successfully"
        )

    except TransformationError as e:
        logger.error(f"Nesting error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in nesting: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.post("/map-fields", response_model=ApiResponse)
async def map_fields(request: FieldMappingRequest):
    """
    Map field names according to a mapping dictionary.
    """
    try:
        # Parse the data
        parsed_data = FormatConverter._parse(request.data, request.data_format, {})

        # Map fields
        mapped = DataTransformer.map_fields(
            parsed_data,
            request.mapping,
            request.drop_unmapped
        )

        # Convert back to format
        result = FormatConverter._serialize(mapped, request.data_format, {})

        return ApiResponse(
            success=True,
            data=result,
            message="Fields mapped successfully"
        )

    except TransformationError as e:
        logger.error(f"Field mapping error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in field mapping: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


# Filtering and Sorting Endpoints
@app.post("/filter", response_model=ApiResponse)
async def filter_data(request: FilterRequest):
    """
    Filter data based on conditions.
    """
    try:
        # Parse the data
        parsed_data = FormatConverter._parse(request.data, request.data_format, {})

        # Ensure it's a list
        if not isinstance(parsed_data, list):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Data must be a list of records for filtering"
            )

        # Filter
        filtered = DataFilter.filter(
            parsed_data,
            request.conditions,
            request.limit,
            request.offset
        )

        # Convert back to format
        result = FormatConverter._serialize(filtered, request.data_format, {})

        return ApiResponse(
            success=True,
            data=result,
            message=f"Filtered {len(filtered)} records"
        )

    except TransformationError as e:
        logger.error(f"Filtering error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in filtering: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.post("/sort", response_model=ApiResponse)
async def sort_data(request: SortRequest):
    """
    Sort data by a field.
    """
    try:
        # Parse the data
        parsed_data = FormatConverter._parse(request.data, request.data_format, {})

        # Ensure it's a list
        if not isinstance(parsed_data, list):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Data must be a list of records for sorting"
            )

        # Sort
        sorted_data = DataFilter.sort(
            parsed_data,
            request.sort_by,
            request.order
        )

        # Convert back to format
        result = FormatConverter._serialize(sorted_data, request.data_format, {})

        return ApiResponse(
            success=True,
            data=result,
            message=f"Sorted {len(sorted_data)} records by {request.sort_by}"
        )

    except TransformationError as e:
        logger.error(f"Sorting error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in sorting: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


# Utility Endpoints
@app.post("/merge", response_model=ApiResponse)
async def merge_datasets(request: MergeRequest):
    """
    Merge multiple datasets.
    """
    try:
        # Parse all datasets
        parsed_datasets = [
            FormatConverter._parse(dataset, request.data_format, {})
            for dataset in request.datasets
        ]

        # Ensure all are lists
        for i, dataset in enumerate(parsed_datasets):
            if not isinstance(dataset, list):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Dataset {i} must be a list of records"
                )

        # Merge
        merged = DataUtilities.merge(parsed_datasets, request.merge_key)

        # Convert back to format
        result = FormatConverter._serialize(merged, request.data_format, {})

        return ApiResponse(
            success=True,
            data=result,
            message=f"Merged {len(request.datasets)} datasets into {len(merged)} records"
        )

    except TransformationError as e:
        logger.error(f"Merge error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in merge: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.post("/deduplicate", response_model=ApiResponse)
async def deduplicate_data(request: DeduplicateRequest):
    """
    Remove duplicate records from dataset.
    """
    try:
        # Parse the data
        parsed_data = FormatConverter._parse(request.data, request.data_format, {})

        # Ensure it's a list
        if not isinstance(parsed_data, list):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Data must be a list of records for deduplication"
            )

        original_count = len(parsed_data)

        # Deduplicate
        deduplicated = DataUtilities.deduplicate(parsed_data, request.keys)

        # Convert back to format
        result = FormatConverter._serialize(deduplicated, request.data_format, {})

        return ApiResponse(
            success=True,
            data=result,
            message=f"Removed {original_count - len(deduplicated)} duplicates, {len(deduplicated)} unique records remaining"
        )

    except TransformationError as e:
        logger.error(f"Deduplication error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in deduplication: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@app.post("/generate-sample", response_model=ApiResponse)
async def generate_sample_data(request: SampleDataRequest):
    """
    Generate sample data from a JSON schema.
    """
    try:
        # Generate sample data
        samples = DataUtilities.generate_sample_data(request.schema, request.count)

        # Convert to requested format
        result = FormatConverter._serialize(samples, request.output_format, {})

        return ApiResponse(
            success=True,
            data=result,
            message=f"Generated {request.count} sample records"
        )

    except TransformationError as e:
        logger.error(f"Sample generation error: {str(e)}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in sample generation: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


# Error handlers
@app.exception_handler(DataConverterException)
async def dataconverter_exception_handler(request, exc):
    """Handle custom DataConverter exceptions."""
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=ApiResponse(
            success=False,
            error=str(exc),
            message="Operation failed"
        ).dict()
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=ApiResponse(
            success=False,
            error="Internal server error",
            message="An unexpected error occurred"
        ).dict()
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
