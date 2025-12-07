"""Storage backend factory."""

from functools import lru_cache
from typing import Optional

from app.core.config import get_settings
from .base import StorageBackend
from .local import LocalStorage


@lru_cache
def get_storage_backend() -> StorageBackend:
    """Get the configured storage backend.
    
    The storage backend is determined by the STORAGE_BACKEND environment variable.
    
    Supported values:
    - "local" (default): Local filesystem storage
    - "s3": AWS S3 or S3-compatible storage
    
    Returns:
        Configured storage backend instance
    """
    settings = get_settings()
    backend = settings.storage_backend.lower()
    
    if backend == "local":
        return LocalStorage(settings.local_storage_path)
    
    elif backend == "s3":
        from .s3 import S3Storage
        return S3Storage(
            bucket=settings.s3_bucket,
            access_key=settings.s3_access_key,
            secret_key=settings.s3_secret_key,
            region=settings.s3_region,
            endpoint_url=settings.s3_endpoint_url or None,
        )
    
    else:
        raise ValueError(
            f"Unknown storage backend: {backend}. "
            f"Supported backends: local, s3"
        )
