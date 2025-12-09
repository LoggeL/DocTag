"""Storage backends package.

This package provides an abstraction layer for file storage,
making it easy to switch between different storage solutions.

Supported backends:
- local: Local filesystem storage (default)
- s3: AWS S3 or S3-compatible storage (MinIO, DigitalOcean Spaces, etc.)

To add a new storage backend:
1. Create a new file in this package (e.g., azure.py)
2. Implement the StorageBackend abstract class
3. Add the backend to the get_storage_backend() factory function
"""

from .base import StorageBackend
from .local import LocalStorage
from .factory import get_storage_backend

__all__ = ["StorageBackend", "LocalStorage", "get_storage_backend"]
