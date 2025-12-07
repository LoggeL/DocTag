FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for docling
RUN apt-get update && apt-get install -y \
    build-essential \
    libpoppler-cpp-dev \
    poppler-utils \
    tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

# Install uv for faster package installation
RUN pip install uv

# Copy dependency files
COPY pyproject.toml ./

# Install dependencies
RUN uv pip install --system -e .

# Copy application code
COPY . .

# Create data directory
RUN mkdir -p /app/data/uploads

# Expose port
EXPOSE 8000

# Default command (can be overridden)
CMD ["python", "run_api.py"]
