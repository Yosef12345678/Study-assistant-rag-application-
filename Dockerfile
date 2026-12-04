# Dockerfile for Maritime Lecturer Backend
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for PDF processing and sentence-transformers
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Pre-download the embedding model to avoid delay at runtime
RUN python -c "from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction; SentenceTransformerEmbeddingFunction()"

# Copy application code
COPY app/ ./app/
COPY main.py .

# Create data and chroma_db directories
RUN mkdir -p /app/data /app/chroma_db

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]