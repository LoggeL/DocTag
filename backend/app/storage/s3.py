"""AWS S3 storage backend.

To use this backend:
1. Install boto3: uv add boto3
2. Set environment variables:
   - S3_BUCKET
   - S3_ACCESS_KEY
   - S3_SECRET_KEY
   - S3_REGION (optional, defaults to us-east-1)
   - S3_ENDPOINT_URL (optional, for S3-compatible services like MinIO)
3. Set STORAGE_BACKEND=s3 in your .env file
"""

from typing import BinaryIO, Optional
import io

from .base import StorageBackend


class S3Storage(StorageBackend):
    """AWS S3 storage backend.
    
    Works with AWS S3 and S3-compatible services (MinIO, DigitalOcean Spaces, etc.)
    """
    
    def __init__(
        self,
        bucket: str,
        access_key: str,
        secret_key: str,
        region: str = "us-east-1",
        endpoint_url: Optional[str] = None,
    ):
        """Initialize S3 storage.
        
        Args:
            bucket: S3 bucket name
            access_key: AWS access key ID
            secret_key: AWS secret access key
            region: AWS region (default: us-east-1)
            endpoint_url: Custom endpoint URL for S3-compatible services
        """
        try:
            import boto3
        except ImportError:
            raise ImportError(
                "boto3 is required for S3 storage. Install it with: uv add boto3"
            )
        
        self.bucket = bucket
        self.client = boto3.client(
            's3',
            aws_access_key_id=access_key,
            aws_secret_access_key=secret_key,
            region_name=region,
            endpoint_url=endpoint_url if endpoint_url else None,
        )
    
    async def save(self, file: BinaryIO, filename: str) -> str:
        """Save a file to S3.
        
        Args:
            file: File-like object to save
            filename: Original filename
            
        Returns:
            S3 key for the saved file
        """
        storage_path = self.generate_storage_path(filename)
        content = file.read()
        
        self.client.put_object(
            Bucket=self.bucket,
            Key=storage_path,
            Body=content,
            ContentType='application/pdf',
        )
        
        return storage_path
    
    async def get(self, storage_path: str) -> bytes:
        """Retrieve a file from S3.
        
        Args:
            storage_path: S3 key returned from save()
            
        Returns:
            File contents as bytes
        """
        response = self.client.get_object(
            Bucket=self.bucket,
            Key=storage_path,
        )
        return response['Body'].read()
    
    async def delete(self, storage_path: str) -> bool:
        """Delete a file from S3.
        
        Args:
            storage_path: S3 key to delete
            
        Returns:
            True if deleted successfully
        """
        try:
            self.client.delete_object(
                Bucket=self.bucket,
                Key=storage_path,
            )
            return True
        except Exception:
            return False
    
    async def exists(self, storage_path: str) -> bool:
        """Check if a file exists in S3.
        
        Args:
            storage_path: S3 key to check
            
        Returns:
            True if file exists
        """
        try:
            self.client.head_object(
                Bucket=self.bucket,
                Key=storage_path,
            )
            return True
        except Exception:
            return False
