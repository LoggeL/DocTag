"""Document database models."""

from datetime import datetime
from enum import Enum
from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, Enum as SQLEnum
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class ProcessingStatus(str, Enum):
    """Document processing status."""
    PENDING = "pending"
    QUEUED = "queued"
    PROCESSING = "processing"
    EXTRACTING = "extracting"
    TAGGING = "tagging"
    COMPLETED = "completed"
    FAILED = "failed"


class Document(Base):
    """Document model for storing PDF metadata and processing results."""
    
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Original file info
    original_filename = Column(String(500), nullable=False)
    file_size = Column(Integer, nullable=False)
    storage_path = Column(String(1000), nullable=False, unique=True)
    content_type = Column(String(100), default="application/pdf")
    
    # Processing status
    status = Column(SQLEnum(ProcessingStatus), default=ProcessingStatus.PENDING, nullable=False)
    error_message = Column(Text, nullable=True)
    
    # Extracted content
    extracted_markdown = Column(Text, nullable=True)
    page_count = Column(Integer, nullable=True)
    
    # LLM-generated metadata
    title = Column(String(500), nullable=True)
    category = Column(String(200), nullable=True)
    tags = Column(JSON, nullable=True)  # List of tags
    summary = Column(Text, nullable=True)
    language = Column(String(50), nullable=True)
    document_type = Column(String(100), nullable=True)  # invoice, contract, report, etc.
    
    # Additional metadata from LLM
    extracted_entities = Column(JSON, nullable=True)  # People, organizations, dates, etc.
    key_topics = Column(JSON, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    processed_at = Column(DateTime, nullable=True)
    
    # Queue job ID for tracking
    job_id = Column(String(100), nullable=True)
    
    def to_dict(self) -> dict:
        """Convert model to dictionary."""
        return {
            "id": self.id,
            "original_filename": self.original_filename,
            "file_size": self.file_size,
            "storage_path": self.storage_path,
            "content_type": self.content_type,
            "status": self.status.value if self.status else None,
            "error_message": self.error_message,
            "extracted_markdown": self.extracted_markdown,
            "page_count": self.page_count,
            "title": self.title,
            "category": self.category,
            "tags": self.tags,
            "summary": self.summary,
            "language": self.language,
            "document_type": self.document_type,
            "extracted_entities": self.extracted_entities,
            "key_topics": self.key_topics,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "processed_at": self.processed_at.isoformat() if self.processed_at else None,
            "job_id": self.job_id,
        }
