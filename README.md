# Document Tagger

A modern document tagging solution with PDF processing and LLM-based metadata extraction.

## Features

- **📄 PDF Upload**: Simple drag-and-drop interface for uploading PDF documents
- **⚡ Queue-Based Processing**: Async document processing with Redis/RQ for scalability
- **🔍 Content Extraction**: Uses Docling for accurate PDF layout and text extraction
- **🏷️ AI Tagging**: Automatic categorization, tagging, and metadata extraction using LLMs
- **📊 Admin Dashboard**: Monitor processing status and view extracted metadata
- **💾 Flexible Storage**: Pluggable storage backend (local filesystem or S3-compatible)

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Frontend  │────▶│   FastAPI   │────▶│    Redis    │
│   (React)   │     │   Backend   │     │   Queue     │
└─────────────┘     └─────────────┘     └──────┬──────┘
                            │                   │
                            ▼                   ▼
                    ┌─────────────┐     ┌─────────────┐
                    │   SQLite/   │     │   Worker    │
                    │  PostgreSQL │     │  (Docling)  │
                    └─────────────┘     └──────┬──────┘
                                               │
                    ┌─────────────┐            │
                    │   Storage   │◀───────────┘
                    │ (Local/S3)  │
                    └─────────────┘
```

## Quick Start

### Prerequisites

- Python 3.10+
- Node.js 18+
- Redis
- (Optional) Docker & Docker Compose

### Option 1: Docker Compose (Recommended)

1. Clone the repository and create a `.env` file:

```bash
cp backend/.env.example .env
```

2. Edit `.env` and add your OpenAI API key:

```env
OPENAI_API_KEY=your-openai-api-key
```

3. Start all services:

```bash
docker-compose up -d
```

4. Access the application:
   - Frontend: http://localhost:5173
   - API: http://localhost:8000

### Option 2: Manual Setup

#### Backend Setup

```bash
cd backend

# Create virtual environment with uv
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv pip install -e .

# Copy and configure environment
cp .env.example .env
# Edit .env with your settings

# Start Redis (required)
redis-server

# Start the API server
uv run python run_api.py

# In a separate terminal, start the worker
uv run python run_worker.py
```

#### Frontend Setup

```bash
cd frontend

# Install dependencies
pnpm install

# Start development server
pnpm run dev
```

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | Database connection string | `sqlite+aiosqlite:///./data/documents.db` |
| `REDIS_URL` | Redis connection URL | `redis://localhost:6379/0` |
| `STORAGE_BACKEND` | Storage backend: `local` or `s3` | `local` |
| `LOCAL_STORAGE_PATH` | Path for local file storage | `./data/uploads` |
| `LLM_PROVIDER` | LLM provider: `openai` or `anthropic` | `openai` |
| `OPENAI_API_KEY` | OpenAI API key | - |
| `ANTHROPIC_API_KEY` | Anthropic API key | - |
| `LLM_MODEL` | LLM model to use | `gpt-4o-mini` |

### S3 Storage Configuration

To use S3 or S3-compatible storage (MinIO, DigitalOcean Spaces, etc.):

```env
STORAGE_BACKEND=s3
S3_BUCKET=your-bucket-name
S3_ACCESS_KEY=your-access-key
S3_SECRET_KEY=your-secret-key
S3_REGION=us-east-1
S3_ENDPOINT_URL=  # Optional, for S3-compatible services
```

Then install boto3:

```bash
uv pip install boto3
```

### Adding Custom Storage Backends

The storage layer uses an abstract base class. To add a new backend:

1. Create a new file in `backend/app/storage/` (e.g., `azure.py`)
2. Implement the `StorageBackend` abstract class:

```python
from .base import StorageBackend

class AzureStorage(StorageBackend):
    async def save(self, file, filename) -> str:
        # Implementation
        pass
    
    async def get(self, storage_path) -> bytes:
        # Implementation
        pass
    
    async def delete(self, storage_path) -> bool:
        # Implementation
        pass
    
    async def exists(self, storage_path) -> bool:
        # Implementation
        pass
```

3. Add the backend to `backend/app/storage/factory.py`

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/documents/upload` | POST | Upload a new PDF document |
| `/api/documents/` | GET | List all documents (with pagination) |
| `/api/documents/{id}` | GET | Get a specific document |
| `/api/documents/{id}/reprocess` | POST | Reprocess a failed document |
| `/api/documents/stats` | GET | Get processing statistics |

## LLM Tagging

The LLM extracts the following metadata from documents:

- **Title**: A concise, descriptive title
- **Category**: Main category (Business, Legal, Technical, etc.)
- **Document Type**: Type of document (Invoice, Contract, Report, etc.)
- **Tags**: 3-7 relevant keywords
- **Summary**: Brief 2-3 sentence summary
- **Language**: Primary language
- **Key Topics**: Main topics covered
- **Extracted Entities**: People, organizations, locations, dates, amounts

## Development

### Project Structure

```
├── backend/
│   ├── app/
│   │   ├── api/           # API routes
│   │   ├── core/          # Configuration, database
│   │   ├── models/        # SQLAlchemy models
│   │   ├── services/      # Business logic (LLM tagging)
│   │   ├── storage/       # Storage backends
│   │   └── workers/       # Background workers
│   ├── run_api.py         # API entry point
│   └── run_worker.py      # Worker entry point
│
├── frontend/
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── pages/         # Page components
│   │   ├── services/      # API client
│   │   └── types/         # TypeScript types
│   └── ...
│
└── docker-compose.yml
```

### Running Tests

```bash
cd backend
uv run pytest
```

## License

MIT License
