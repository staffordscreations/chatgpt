"""Application configuration utilities."""
from __future__ import annotations

import os
from functools import lru_cache
from typing import Optional

from pydantic import BaseSettings, Field, HttpUrl, validator


class Settings(BaseSettings):
    """Centralised application configuration."""

    database_url: str = Field(
        default="postgresql+psycopg2://postgres:postgres@localhost:5432/civic_data",
        description="SQLAlchemy database connection string.",
    )
    test_database_url: str = Field(
        default="sqlite+pysqlite:///./civic_data_test.db",
        description="File-based database for tests.",
    )
    secret_key: str = Field(default="change-me", description="Used for signing tokens.")
    api_key: Optional[str] = Field(default=None, description="API key required for protected endpoints.")
    scheduler_timezone: str = Field(default="UTC", description="Timezone for scheduled jobs.")
    ingestion_enabled: bool = Field(default=True, description="Toggle ingestion jobs.")
    ingestion_interval_minutes: int = Field(default=60, description="Frequency for ingestion jobs.")
    geocoding_provider: str = Field(default="internal", description="Provider to use for geocoding enrichment.")
    allowed_origins: list[str] = Field(default_factory=lambda: ["*"])
    enable_graphql: bool = Field(default=True)
    log_level: str = Field(default="INFO")

    fbi_crime_data_terms: HttpUrl = Field(
        default="https://crime-data-explorer.fr.cloud.gov/pages/downloads-and-docs",
        description="FBI Crime Data API terms of use.",
    )
    us_courts_pacer_terms: HttpUrl = Field(
        default="https://www.pacer.gov/documents/termsofuse.pdf",
        description="PACER terms of use for judiciary data.",
    )

    class Config:
        env_file = ".env"
        case_sensitive = False

    @validator("database_url", pre=True)
    def _expand_database_url(cls, value: str) -> str:
        return os.path.expandvars(value)

    @validator("allowed_origins", pre=True)
    def _parse_origins(cls, value):
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value


@lru_cache()
def get_settings() -> Settings:
    return Settings()


__all__ = ["Settings", "get_settings"]
