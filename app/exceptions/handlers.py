"""Exception handlers for application-level custom errors."""

from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.logging import logger
from app.exceptions.business import BusinessLogicException

async def business_exception_handler(
    _: Request, exc: BusinessLogicException
) -> JSONResponse:
    """Return a standardized JSON response for business exceptions."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.error_code,
            "message": exc.message,
        },
    )


async def unhandled_exception_handler(
    request: Request, exc: Exception
) -> JSONResponse:
    """Return a safe JSON response for unhandled runtime exceptions."""
    logger.exception("Unhandled error while processing %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={
            "error": "internal_server_error",
            "message": "An unexpected error occurred. Please try again later.",
        },
    )

