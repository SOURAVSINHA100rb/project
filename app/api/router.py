"""API router composition module."""

from fastapi import APIRouter

from app.modules.address.router import router as address_router


api_router = APIRouter()
api_router.include_router(address_router)

