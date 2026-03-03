"""Exception handlers for application-level custom errors."""

from fastapi import Request
from fastapi.responses import JSONResponse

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

