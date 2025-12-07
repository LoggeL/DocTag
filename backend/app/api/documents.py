"""Document API routes."""

from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from redis import Redis
from rq import Queue

from app.core.config import get_settings
from app.core.database import get_db
from app.models.document import Document, ProcessingStatus
from app.storage import get_storage_backend

router = APIRouter(prefix="/api/documents", tags=["documents"])


def get_queue() -> Queue:
    """Get the Redis queue for document processing."""
    settings = get_settings()
    redis_conn = Redis.from_url(settings.redis_url)
    return Queue("document_processing", connection=redis_conn)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
):
    """Upload a new PDF document for processing.
    
    The document will be saved to storage and queued for processing.
    """
    # Validate file type
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )
    
    if not file.content_type or 'pdf' not in file.content_type.lower():
        raise HTTPException(
            status_code=400,
            detail="Invalid content type. Only PDF files are supported"
        )
    
    # Get file size
    file.file.seek(0, 2)  # Seek to end
    file_size = file.file.tell()
    file.file.seek(0)  # Seek back to start
    
    # Save to storage
    storage = get_storage_backend()
    storage_path = await storage.save(file.file, file.filename)
    
    # Create database record
    document = Document(
        original_filename=file.filename,
        file_size=file_size,
        storage_path=storage_path,
        content_type=file.content_type or "application/pdf",
        status=ProcessingStatus.PENDING,
    )
    
    db.add(document)
    await db.commit()
    await db.refresh(document)
    
    # Queue for processing
    try:
        queue = get_queue()
        job = queue.enqueue(
            "app.workers.processor.process_document",
            document.id,
            job_timeout="30m",  # 30 minute timeout
        )
        
        # Update with job ID
        document.job_id = job.id
        document.status = ProcessingStatus.QUEUED
        await db.commit()
        
    except Exception as e:
        # If queue fails, document is still saved and can be reprocessed later
        document.error_message = f"Failed to queue: {str(e)}"
        await db.commit()
    
    return {
        "id": document.id,
        "filename": document.original_filename,
        "status": document.status.value,
        "message": "Document uploaded and queued for processing"
    }


@router.get("/")
async def list_documents(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    status: Optional[str] = None,
    search: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
):
    """List all documents with pagination and filtering.
    
    Admin endpoint to view all documents and their processing status.
    """
    # Build query
    query = select(Document)
    count_query = select(func.count(Document.id))
    
    # Filter by status
    if status:
        try:
            status_enum = ProcessingStatus(status)
            query = query.filter(Document.status == status_enum)
            count_query = count_query.filter(Document.status == status_enum)
        except ValueError:
            pass
    
    # Search by filename or title
    if search:
        search_filter = (
            Document.original_filename.ilike(f"%{search}%") |
            Document.title.ilike(f"%{search}%")
        )
        query = query.filter(search_filter)
        count_query = count_query.filter(search_filter)
    
    # Get total count
    total_result = await db.execute(count_query)
    total = total_result.scalar()
    
    # Apply pagination
    offset = (page - 1) * limit
    query = query.order_by(Document.created_at.desc()).offset(offset).limit(limit)
    
    # Execute query
    result = await db.execute(query)
    documents = result.scalars().all()
    
    return {
        "documents": [doc.to_dict() for doc in documents],
        "total": total,
        "page": page,
        "limit": limit,
        "pages": (total + limit - 1) // limit,
    }


@router.get("/stats")
async def get_stats(db: AsyncSession = Depends(get_db)):
    """Get document processing statistics."""
    
    # Total documents
    total_result = await db.execute(select(func.count(Document.id)))
    total = total_result.scalar()
    
    # Count by status
    status_counts = {}
    for status in ProcessingStatus:
        count_query = select(func.count(Document.id)).filter(
            Document.status == status
        )
        result = await db.execute(count_query)
        status_counts[status.value] = result.scalar()
    
    return {
        "total": total,
        "by_status": status_counts,
    }


@router.get("/{document_id}")
async def get_document(
    document_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Get a specific document by ID."""
    result = await db.execute(
        select(Document).filter(Document.id == document_id)
    )
    document = result.scalar_one_or_none()
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    return document.to_dict()


@router.post("/{document_id}/reprocess")
async def reprocess_document(
    document_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Reprocess a failed document."""
    result = await db.execute(
        select(Document).filter(Document.id == document_id)
    )
    document = result.scalar_one_or_none()
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    # Reset status
    document.status = ProcessingStatus.PENDING
    document.error_message = None
    await db.commit()
    
    # Queue for processing
    try:
        queue = get_queue()
        job = queue.enqueue(
            "app.workers.processor.process_document",
            document.id,
            job_timeout="30m",
        )
        
        document.job_id = job.id
        document.status = ProcessingStatus.QUEUED
        await db.commit()
        
        return {"message": "Document queued for reprocessing", "job_id": job.id}
        
    except Exception as e:
        document.error_message = f"Failed to queue: {str(e)}"
        await db.commit()
        raise HTTPException(
            status_code=500,
            detail=f"Failed to queue document: {str(e)}"
        )
