"""Configuration management for the Legal Email Assistant."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    google_api_key: str
    gemini_model: str = "gemini-2.0-flash-exp:lite"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()

