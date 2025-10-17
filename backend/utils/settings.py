# backend/utils/settings.py
import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings(BaseSettings):
    """
    Centralized settings manager for finSight-agent.
    Handles all environment variables, API keys, and configuration.
    """
    # === API Keys ===
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    alphavantage_api_key: str = os.getenv("ALPHAVANTAGE_API_KEY", "WWMNTB32K34IZ4Z3")
    
    # === Environment ===
    environment: str = os.getenv("ENV", "development")
    
    # === Directories ===
    base_dir: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir: str = os.path.join(base_dir, "data")
    sample_reports_dir: str = os.path.join(data_dir, "sample_reports")
    
    # === Vector DB / Model Configs (to be used in Week 2–3) ===
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "text-embedding-3-large")
    vector_db_path: str = os.getenv("VECTOR_DB_PATH", os.path.join(data_dir, "vector_store.faiss"))

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Initialize settings instance
settings = Settings()


if __name__ == "__main__":
    # Quick test to verify environment is loaded
    print("Environment:", settings.environment)
    print("OpenAI Key Found:", bool(settings.openai_api_key))
    print("AlphaVantage Key Found:", bool(settings.alphavantage_api_key))
    print("Data Directory:", settings.data_dir)
