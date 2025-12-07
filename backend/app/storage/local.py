"""Local filesystem storage backend."""

import aiofiles
import aiofiles.os
from pathlib import Path
from typing import BinaryIO

from .base import StorageBackend


class LocalStorage(StorageBackend):
    """Local filesystem storage backend.
    
    Stores files in a local directory structure.
    """
    
    def __init__(self, base_path: str):
        """Initialize local storage.
        
        Args:
            base_path: Base directory for file storage
        """
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)
    
    async def save(self, file: BinaryIO, filename: str) -> str:
        """Save a file to local storage.
        
        Args:
            file: File-like object to save
            filename: Original filename
            
        Returns:
            Storage path for the saved file
        """
        storage_path = self.generate_storage_path(filename)
        full_path = self.base_path / storage_path
        
        # Ensure parent directory exists
        full_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Read content and save
        content = file.read()
        async with aiofiles.open(full_path, 'wb') as f:
            await f.write(content)
        
        return storage_path
    
    async def get(self, storage_path: str) -> bytes:
        """Retrieve a file from local storage.
        
        Args:
            storage_path: Storage path returned from save()
            
        Returns:
            File contents as bytes
        """
        full_path = self.base_path / storage_path
        async with aiofiles.open(full_path, 'rb') as f:
            return await f.read()
    
    async def delete(self, storage_path: str) -> bool:
        """Delete a file from local storage.
        
        Args:
            storage_path: Storage path to delete
            
        Returns:
            True if deleted successfully
        """
        full_path = self.base_path / storage_path
        try:
            await aiofiles.os.remove(full_path)
            return True
        except FileNotFoundError:
            return False
    
    async def exists(self, storage_path: str) -> bool:
        """Check if a file exists in local storage.
        
        Args:
            storage_path: Storage path to check
            
        Returns:
            True if file exists
        """
        full_path = self.base_path / storage_path
        return await aiofiles.os.path.exists(full_path)
    
    def get_full_path(self, storage_path: str) -> Path:
        """Get the full filesystem path for a storage path.
        
        Args:
            storage_path: Storage path
            
        Returns:
            Full filesystem path
        """
        return self.base_path / storage_path
