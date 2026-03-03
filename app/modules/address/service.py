"""Service layer for address CRUD and proximity lookups."""

from geopy.distance import geodesic

from app.core.logging import logger
from app.exceptions.business import (
    AddressNotFoundException,
    BusinessLogicException,
    InternalServerException,
)
from app.models.address import Address
from app.modules.address.crud import AddressCrud
from app.modules.address.schema import AddressCreate, AddressUpdate, NearbyAddressRead


class AddressService:
    """Business logic for managing address entities."""

    def __init__(self):
        self.crud = AddressCrud()

    async def create_address(self, payload: AddressCreate) -> Address:
        """Create a new address record."""
        try:
            logger.info("Creating address '%s'.", payload.name)
            return await self.crud.create(payload)
        except BusinessLogicException:
            raise
        except Exception:
            logger.exception("Failed to create address '%s'.", payload.name)
            raise InternalServerException()

    async def get_address(self, address_id: int) -> Address:
        """Get an address by id or raise a business exception."""
        try:
            address = await self.crud.get_by_id(address_id)
            if address is None:
                logger.warning("Address id=%s not found.", address_id)
                raise AddressNotFoundException(address_id)
            return address
        except BusinessLogicException:
            raise
        except Exception:
            logger.exception("Failed to get address id=%s.", address_id)
            raise InternalServerException()

    async def list_addresses(self) -> list[Address]:
        """List all address records."""
        try:
            addresses = await self.crud.list_all()
            logger.info("Fetched %s addresses.", len(addresses))
            return addresses
        except BusinessLogicException:
            raise
        except Exception:
            logger.exception("Failed to list addresses.")
            raise InternalServerException()

    async def update_address(self, address_id: int, payload: AddressUpdate) -> Address:
        """Update an address by id."""
        try:
            logger.info("Updating address id=%s.", address_id)
            address = await self.crud.update(address_id, payload)
            if address is None:
                logger.warning("Address id=%s not found.", address_id)
                raise AddressNotFoundException(address_id)
            return address
        except BusinessLogicException:
            raise
        except Exception:
            logger.exception("Failed to update address id=%s.", address_id)
            raise InternalServerException()

    async def delete_address(self, address_id: int) -> None:
        """Delete an address by id."""
        try:
            logger.info("Deleting address id=%s.", address_id)
            deleted = await self.crud.delete(address_id)
            if not deleted:
                logger.warning("Address id=%s not found.", address_id)
                raise AddressNotFoundException(address_id)
        except BusinessLogicException:
            raise
        except Exception:
            logger.exception("Failed to delete address id=%s.", address_id)
            raise InternalServerException()

    async def get_nearby_addresses(
        self, latitude: float, longitude: float, distance_km: float
    ) -> list[NearbyAddressRead]:
        """Return all addresses within the given distance in kilometers."""
        try:
            source_point = (latitude, longitude)
            nearby_addresses: list[NearbyAddressRead] = []

            for address in await self.crud.list_all():
                target_point = (address.latitude, address.longitude)
                try:
                    calculated_distance = geodesic(source_point, target_point).km
                except (TypeError, ValueError):
                    logger.warning(
                        "Skipping address id=%s due to invalid coordinates (%s, %s).",
                        address.id,
                        address.latitude,
                        address.longitude,
                    )
                    continue

                if calculated_distance <= distance_km:
                    nearby_addresses.append(
                        NearbyAddressRead(
                            id=address.id,
                            name=address.name,
                            line1=address.line1,
                            city=address.city,
                            state=address.state,
                            postal_code=address.postal_code,
                            country=address.country,
                            latitude=address.latitude,
                            longitude=address.longitude,
                            distance_km=round(calculated_distance, 4),
                        )
                    )

            logger.info(
                "Found %s nearby addresses within %.2f km.",
                len(nearby_addresses),
                distance_km,
            )
            return nearby_addresses
        except BusinessLogicException:
            raise
        except Exception:
            logger.exception("Failed to fetch nearby addresses.")
            raise InternalServerException()

