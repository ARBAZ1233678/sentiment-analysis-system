"""Configuration management."""
import os
from pathlib import Path
from typing import List
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application configuration."""

    # Application
    APP_NAME: str = os.getenv("APP_NAME", "Sentiment Analysis System")
    ENV: str = os.getenv("ENV", "development")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    # Paths
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent
    DATA_DIR: Path = BASE_DIR / "data"
    MODEL_CACHE_DIR: Path = BASE_DIR / "models" / "cache"

    # Models
    DEFAULT_MODEL: str = os.getenv("DEFAULT_MODEL", "vader")
    TRANSFORMER_MODEL: str = os.getenv("TRANSFORMER_MODEL", "distilbert-base-multilingual-cased")
    USE_GPU: bool = os.getenv("USE_GPU", "false").lower() == "true"

    # API
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", "8000"))
    API_WORKERS: int = int(os.getenv("API_WORKERS", "4"))

    # Processing
    BATCH_SIZE: int = int(os.getenv("BATCH_SIZE", "32"))
    MAX_TEXT_LENGTH: int = int(os.getenv("MAX_TEXT_LENGTH", "512"))

    # Language
    DEFAULT_LANGUAGE: str = os.getenv("DEFAULT_LANGUAGE", "en")
    AUTO_DETECT_LANGUAGE: bool = os.getenv("AUTO_DETECT_LANGUAGE", "true").lower() == "true"

    @classmethod
    def create_directories(cls) -> None:
        """Create necessary directories."""
        for dir_path in [cls.DATA_DIR, cls.MODEL_CACHE_DIR]:
            dir_path.mkdir(parents=True, exist_ok=True)
