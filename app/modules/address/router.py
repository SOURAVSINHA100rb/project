"""Route handlers for address operations."""

from typing import Annotated

from fastapi import APIRouter, Path, Query, Response, status

from app.core.logging import logger
from app.exceptions.business import BusinessLogicException, InternalServerException
from app.modules.address.schema import (
    AddressCreate,
    AddressRead,
    AddressUpdate,
    NearbyAddressRead,
)
from app.modules.address.service import AddressService


router = APIRouter(prefix="/addresses", tags=["addresses"])


@router.post("", response_model=AddressRead, status_code=status.HTTP_201_CREATED)
async def create_address(payload: AddressCreate) -> AddressRead:
    """Create a new address in the address book."""
    try:
        service = AddressService()
        address = await service.create_address(payload)
        return AddressRead.model_validate(address)
    except BusinessLogicException:
        raise
    except Exception:
        logger.exception("Unhandled router error on POST /addresses.")
        raise InternalServerException()


@router.get("", response_model=list[AddressRead], status_code=status.HTTP_200_OK)
async def list_addresses() -> list[AddressRead]:
    """Return all addresses from the address book."""
    try:
        service = AddressService()
        addresses = await service.list_addresses()
        return [AddressRead.model_validate(item) for item in addresses]
    except BusinessLogicException:
        raise
    except Exception:
        logger.exception("Unhandled router error on GET /addresses.")
        raise InternalServerException()


@router.get("/nearby", response_model=list[NearbyAddressRead], status_code=status.HTTP_200_OK)
async def get_nearby_addresses(
    latitude: float = Query(..., ge=-90, le=90, allow_inf_nan=False),
    longitude: float = Query(..., ge=-180, le=180, allow_inf_nan=False),
    distance_km: float = Query(..., gt=0, allow_inf_nan=False),
) -> list[NearbyAddressRead]:
    """Return addresses within the given distance from provided coordinates."""
    try:
        service = AddressService()
        return await service.get_nearby_addresses(latitude, longitude, distance_km)
    except BusinessLogicException:
        raise
    except Exception:
        logger.exception("Unhandled router error on GET /addresses/nearby.")
        raise InternalServerException()


@router.get("/{address_id}", response_model=AddressRead, status_code=status.HTTP_200_OK)
async def get_address(address_id: Annotated[int, Path(gt=0)]) -> AddressRead:
    """Return one address by id."""
    try:
        service = AddressService()
        address = await service.get_address(address_id)
        return AddressRead.model_validate(address)
    except BusinessLogicException:
        raise
    except Exception:
        logger.exception("Unhandled router error on GET /addresses/%s.", address_id)
        raise InternalServerException()


@router.put("/{address_id}", response_model=AddressRead, status_code=status.HTTP_200_OK)
async def update_address(
    address_id: Annotated[int, Path(gt=0)], payload: AddressUpdate
) -> AddressRead:
    """Update one address by id."""
    try:
        service = AddressService()
        address = await service.update_address(address_id, payload)
        return AddressRead.model_validate(address)
    except BusinessLogicException:
        raise
    except Exception:
        logger.exception("Unhandled router error on PUT /addresses/%s.", address_id)
        raise InternalServerException()


@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_address(address_id: Annotated[int, Path(gt=0)]) -> Response:
    """Delete one address by id."""
    try:
        service = AddressService()
        await service.delete_address(address_id)
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    except BusinessLogicException:
        raise
    except Exception:
        logger.exception("Unhandled router error on DELETE /addresses/%s.", address_id)
        raise InternalServerException()
