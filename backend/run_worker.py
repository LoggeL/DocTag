#!/usr/bin/env python
"""Run the RQ worker for document processing."""

import sys
from pathlib import Path

# Add the backend directory to the path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from redis import Redis
from rq import Worker, Queue, Connection

from app.core.config import get_settings


def main():
    """Start the RQ worker."""
    settings = get_settings()
    
    redis_conn = Redis.from_url(settings.redis_url)
    
    with Connection(redis_conn):
        queues = [Queue("document_processing")]
        worker = Worker(queues)
        
        print(f"Starting worker, listening on queues: {[q.name for q in queues]}")
        print(f"Redis URL: {settings.redis_url}")
        print(f"Storage backend: {settings.storage_backend}")
        print(f"LLM provider: {settings.llm_provider}")
        
        worker.work()


if __name__ == "__main__":
    main()
