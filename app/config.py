from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    groq_api_key: str
    groq_base_url: str = "https://api.groq.com/openai/v1"
    llm_model: str = "openai/gpt-oss-20b"

    # Use environment variables with defaults for Docker
    chroma_path: str = os.getenv("CHROMA_PATH", "./chroma_db")
    data_path: str = os.getenv("DATA_PATH", "./data")

    chunk_size: int = 500
    chunk_overlap: int = 50
    top_k: int = 4
    escalation_threshold: float = 0.75

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()