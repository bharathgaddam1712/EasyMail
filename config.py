"""Configuration management for the Legal Email Assistant."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # OpenAI Configuration (Primary and only provider)
    openai_api_key: Optional[str] = None
    openai_model: str = "gpt-4o-mini"  # Fast and cost-effective, or use "gpt-4o" for best quality

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
        extra = "ignore"  # Ignore extra fields in .env (like old HuggingFace settings)


# Global settings instance
settings = Settings()
