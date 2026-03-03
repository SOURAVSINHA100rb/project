"""Application entrypoint and FastAPI app factory."""

import logging

from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings
from app.core.logging import configure_logging
from app.db.base import Base
from app.db.session import engine
from app.exceptions.business import BusinessLogicException
from app.exceptions.handlers import business_exception_handler


configure_logging()
logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    app = FastAPI(title=settings.app_name, version=settings.app_version, debug=settings.debug)

    # Register custom exception handling for domain-level failures.
    app.add_exception_handler(BusinessLogicException, business_exception_handler)

    @app.on_event("startup")
    def on_startup() -> None:
        """Initialize required infrastructure during app startup."""
        logger.info("Starting up application and ensuring database tables exist.")
        Base.metadata.create_all(bind=engine)

    @app.get("/", tags=["health"])
    def health_check() -> dict[str, str]:
        """Basic health endpoint for quick checks."""
        return {"status": "ok"}

    app.include_router(api_router, prefix=settings.api_prefix)
    return app


app = create_app()

