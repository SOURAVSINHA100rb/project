"""Logging configuration helpers for the API."""

import logging

from app.core.config import settings

logger = logging.getLogger("app")


def configure_logging() -> None:
    """Configure root logging for the entire application."""
    logging.basicConfig(
        level=settings.log_level.upper(),
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    )

