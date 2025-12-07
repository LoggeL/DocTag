"""Abstract base class for storage backends."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import BinaryIO, Optional
import uuid


class StorageBackend(ABC):
    """Abstract base class for storage backends.
    
    Implement this interface to add support for new storage solutions.
    """
    
    @abstractmethod
    async def save(self, file: BinaryIO, filename: str) -> str:
        """Save a file to storage.
        
        Args:
            file: File-like object to save
            filename: Original filename
            
        Returns:
            Storage path/key for the saved file
        """
        pass
    
    @abstractmethod
    async def get(self, storage_path: str) -> bytes:
        """Retrieve a file from storage.
        
        Args:
            storage_path: Storage path/key returned from save()
            
        Returns:
            File contents as bytes
        """
        pass
    
    @abstractmethod
    async def delete(self, storage_path: str) -> bool:
        """Delete a file from storage.
        
        Args:
            storage_path: Storage path/key to delete
            
        Returns:
            True if deleted successfully
        """
        pass
    
    @abstractmethod
    async def exists(self, storage_path: str) -> bool:
        """Check if a file exists in storage.
        
        Args:
            storage_path: Storage path/key to check
            
        Returns:
            True if file exists
        """
        pass
    
    def generate_storage_path(self, filename: str) -> str:
        """Generate a unique storage path for a file.
        
        Args:
            filename: Original filename
            
        Returns:
            Unique storage path
        """
        ext = Path(filename).suffix
        unique_id = uuid.uuid4().hex
        return f"{unique_id}{ext}"
