from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    groq_api_key: str
    groq_base_url: str = "https://api.groq.com/openai/v1"
    llm_model: str = "openai/gpt-oss-20b"

    chroma_path: str = "./chroma_db"
    data_path: str = "./data"

    chunk_size: int = 500
    chunk_overlap: int = 50
    top_k: int = 4
    escalation_threshold: float = 0.75

    class Config:
        env_file = ".env"

settings = Settings()