#!/usr/bin/env python
"""
Run ingestion inside Docker container.
Usage: docker compose run --rm backend python ingest_docker.py
"""
import os
import sys

# Ensure paths are set for Docker
os.environ.setdefault("CHROMA_PATH", "/app/chroma_db")
os.environ.setdefault("DATA_PATH", "/app/data")

# Now import and run
from app.ingest import ingest_all

if __name__ == "__main__":
    print("🐳 Running ingestion in Docker container...")
    print(f"   Data path: {os.getenv('DATA_PATH')}")
    print(f"   Chroma path: {os.getenv('CHROMA_PATH')}")
    ingest_all()
    print("✅ Ingestion complete - chroma_db is ready in Docker volume")