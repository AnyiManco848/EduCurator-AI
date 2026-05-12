# Configuración centralizada de la aplicación usando Pydantic Settings y python-dotenv.

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # App
    app_name: str = "EduCurator AI"
    debug: bool = False

    # LLM
    openai_api_key: str = ""
    openai_model: str = "gpt-4o"
    llm_provider: str = "openai"  # openai | gemini | ollama

    # Embeddings
    embedding_provider: str = "sentence_transformers"
    embedding_model: str = "all-MiniLM-L6-v2"
    openai_embedding_model: str = "text-embedding-3-small"

    # ChromaDB
    chroma_host: str = "localhost"
    chroma_port: int = 8000
    chroma_collection: str = "educurator"

    # SQLite
    database_url: str = "sqlite:///./data/educurator.db"

    # Langfuse
    langfuse_public_key: str = ""
    langfuse_secret_key: str = ""
    langfuse_host: str = "https://cloud.langfuse.com"

    # Paths
    upload_dir: str = "data/uploads"
    processed_dir: str = "data/processed"
    archived_dir: str = "data/archived"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


def get_settings() -> Settings:
    pass
