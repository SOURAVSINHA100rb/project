"""Route handlers for address operations."""

import logging

from fastapi import APIRouter, Query, Response, status

from app.modules.address.schema import (
    AddressCreate,
    AddressRead,
    AddressUpdate,
    NearbyAddressRead,
)
from app.modules.address.service import AddressService


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/addresses", tags=["addresses"])


@router.post("", response_model=AddressRead, status_code=status.HTTP_201_CREATED)
def create_address(payload: AddressCreate) -> AddressRead:
    """Create a new address in the address book."""
    logger.info("POST /addresses requested.")
    service = AddressService()
    address = service.create_address(payload)
    return AddressRead.model_validate(address)


@router.get("", response_model=list[AddressRead], status_code=status.HTTP_200_OK)
def list_addresses() -> list[AddressRead]:
    """Return all addresses from the address book."""
    logger.info("GET /addresses requested.")
    service = AddressService()
    addresses = service.list_addresses()
    return [AddressRead.model_validate(item) for item in addresses]


@router.get("/nearby", response_model=list[NearbyAddressRead], status_code=status.HTTP_200_OK)
def get_nearby_addresses(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    distance_km: float = Query(..., gt=0),
) -> list[NearbyAddressRead]:
    """Return addresses within the given distance from provided coordinates."""
    logger.info("GET /addresses/nearby requested.")
    service = AddressService()
    return service.get_nearby_addresses(latitude, longitude, distance_km)


@router.get("/{address_id}", response_model=AddressRead, status_code=status.HTTP_200_OK)
def get_address(address_id: int) -> AddressRead:
    """Return one address by id."""
    logger.info("GET /addresses/%s requested.", address_id)
    service = AddressService()
    address = service.get_address(address_id)
    return AddressRead.model_validate(address)


@router.put("/{address_id}", response_model=AddressRead, status_code=status.HTTP_200_OK)
def update_address(address_id: int, payload: AddressUpdate) -> AddressRead:
    """Update one address by id."""
    logger.info("PUT /addresses/%s requested.", address_id)
    service = AddressService()
    address = service.update_address(address_id, payload)
    return AddressRead.model_validate(address)


@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_address(address_id: int) -> Response:
    """Delete one address by id."""
    logger.info("DELETE /addresses/%s requested.", address_id)
    service = AddressService()
    service.delete_address(address_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
