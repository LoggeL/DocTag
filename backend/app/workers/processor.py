"""Document processing worker.

This module contains the worker functions that process documents
from the message queue.
"""

import os
import sys
from datetime import datetime
from pathlib import Path

# Add the backend directory to the path for worker process
backend_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(backend_dir))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings
from app.models.document import Document, ProcessingStatus
from app.services.llm_tagger import get_llm_tagger
from app.storage.factory import get_storage_backend


def get_sync_db_session():
    """Get a synchronous database session for the worker."""
    settings = get_settings()
    # Convert async URL to sync URL
    db_url = settings.database_url.replace("+aiosqlite", "")
    engine = create_engine(db_url)
    Session = sessionmaker(bind=engine)
    return Session()


def process_document(document_id: int):
    """Process a document: extract content and generate tags.
    
    This function is called by the RQ worker.
    
    Args:
        document_id: ID of the document to process
    """
    print(f"[Worker] Starting to process document {document_id}")
    
    session = get_sync_db_session()
    settings = get_settings()
    
    try:
        # Get the document
        document = session.query(Document).filter(Document.id == document_id).first()
        if not document:
            print(f"[Worker] Document {document_id} not found")
            return
        
        # Update status to processing
        document.status = ProcessingStatus.PROCESSING
        session.commit()
        
        print(f"[Worker] Processing document: {document.original_filename}")
        
        # Get file from storage
        storage = get_storage_backend()
        
        # For local storage, get the file path directly
        if hasattr(storage, 'get_full_path'):
            file_path = storage.get_full_path(document.storage_path)
        else:
            # For cloud storage, download to temp file
            import tempfile
            import asyncio
            content = asyncio.get_event_loop().run_until_complete(
                storage.get(document.storage_path)
            )
            with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as f:
                f.write(content)
                file_path = Path(f.name)
        
        # Extract content using docling
        document.status = ProcessingStatus.EXTRACTING
        session.commit()
        
        print(f"[Worker] Extracting content from {file_path}")
        markdown_content, page_count = extract_with_docling(file_path)
        
        document.extracted_markdown = markdown_content
        document.page_count = page_count
        session.commit()
        
        print(f"[Worker] Extracted {page_count} pages, {len(markdown_content)} chars of markdown")
        
        # Tag document with LLM
        document.status = ProcessingStatus.TAGGING
        session.commit()
        
        print(f"[Worker] Tagging document with LLM")
        
        # Check if LLM is configured
        if settings.openai_api_key or settings.anthropic_api_key:
            tagger = get_llm_tagger()
            tags = tagger.tag_document(markdown_content)
            
            document.title = tags.title
            document.category = tags.category
            document.tags = tags.tags
            document.summary = tags.summary
            document.language = tags.language
            document.document_type = tags.document_type
            document.key_topics = tags.key_topics
            document.extracted_entities = tags.extracted_entities
        else:
            print(f"[Worker] No LLM API key configured, skipping tagging")
            document.title = document.original_filename
            document.category = "Untagged"
            document.tags = []
            document.summary = "LLM tagging not configured. Set OPENAI_API_KEY or ANTHROPIC_API_KEY."
        
        # Mark as completed
        document.status = ProcessingStatus.COMPLETED
        document.processed_at = datetime.utcnow()
        session.commit()
        
        print(f"[Worker] Document {document_id} processed successfully")
        
    except Exception as e:
        print(f"[Worker] Error processing document {document_id}: {str(e)}")
        import traceback
        traceback.print_exc()
        
        # Mark as failed
        if document:
            document.status = ProcessingStatus.FAILED
            document.error_message = str(e)
            session.commit()
    
    finally:
        session.close()


def extract_with_docling(file_path: Path) -> tuple[str, int]:
    """Extract content from PDF using docling.
    
    Args:
        file_path: Path to the PDF file
        
    Returns:
        Tuple of (markdown_content, page_count)
    """
    from docling.document_converter import DocumentConverter
    
    converter = DocumentConverter()
    result = converter.convert(str(file_path))
    
    # Get markdown content
    markdown_content = result.document.export_to_markdown()
    
    # Get page count
    page_count = len(result.document.pages) if hasattr(result.document, 'pages') else 1
    
    return markdown_content, page_count
