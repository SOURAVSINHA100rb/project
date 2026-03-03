"""Application configuration using environment variables."""

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.db.constants import API_HOST, API_PORT, DB_NAME


class Settings(BaseSettings):
    """Runtime configuration for the application."""

    app_name: str = "Address Book API"
    app_version: str = "1.0.0"
    debug: bool = False
    database_url: str = f"sqlite:///./{DB_NAME}"
    api_prefix: str = "/api/v1"
    api_host: str = API_HOST
    api_port: int = API_PORT
    log_level: str = "INFO"

    @field_validator("database_url")
    @classmethod
    def validate_sqlite_url(cls, value: str) -> str:
        """Ensure the application uses SQLite only."""
        if not value.startswith("sqlite:///"):
            raise ValueError("Only SQLite is supported. Use DATABASE_URL=sqlite:///./address_book.db")
        return value

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()

