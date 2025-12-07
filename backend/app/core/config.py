"""Application configuration settings."""

from pathlib import Path
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # App settings
    app_name: str = "Document Tagger"
    debug: bool = False
    
    # Database
    database_url: str = "sqlite+aiosqlite:///./data/documents.db"
    
    # Redis for message queue
    redis_url: str = "redis://localhost:6379/0"
    
    # Storage settings
    storage_backend: str = "local"  # "local", "s3", "azure", "gcs"
    local_storage_path: str = "./data/uploads"
    
    # S3 settings (optional)
    s3_bucket: str = ""
    s3_access_key: str = ""
    s3_secret_key: str = ""
    s3_region: str = "us-east-1"
    s3_endpoint_url: str = ""
    
    # Azure Blob settings (optional)
    azure_connection_string: str = ""
    azure_container: str = ""
    
    # GCS settings (optional)
    gcs_bucket: str = ""
    gcs_credentials_path: str = ""
    
    # LLM settings
    llm_provider: str = "openai"  # "openai" or "anthropic"
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    llm_model: str = "gpt-4o-mini"  # or "claude-3-haiku-20240307"
    
    # CORS
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
