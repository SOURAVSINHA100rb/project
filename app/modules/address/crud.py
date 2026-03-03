"""CRUD layer for address persistence operations."""

import asyncio

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from app.core.logging import logger
from app.db.session import SessionLocal
from app.models.address import Address
from app.modules.address.schema import AddressCreate, AddressUpdate

class AddressCrud:
    """Encapsulates all database operations for addresses."""

    async def create(self, payload: AddressCreate) -> Address:
        """Create and persist a new address record."""
        try:
            def _create() -> Address:
                with SessionLocal() as db:
                    new_address = Address(**payload.model_dump())
                    db.add(new_address)
                    db.commit()
                    db.refresh(new_address)
                    return new_address

            return await asyncio.to_thread(_create)
        except SQLAlchemyError:
            logger.exception("Database error while creating address.")
            raise
        except Exception:
            logger.exception("Unexpected error while creating address.")
            raise

    async def get_by_id(self, address_id: int) -> Address | None:
        """Fetch an address by its primary key."""
        try:
            def _get_by_id() -> Address | None:
                with SessionLocal() as db:
                    return db.get(Address, address_id)

            return await asyncio.to_thread(_get_by_id)
        except SQLAlchemyError:
            logger.exception("Database error while fetching address id=%s.", address_id)
            raise
        except Exception:
            logger.exception("Unexpected error while fetching address id=%s.", address_id)
            raise

    async def list_all(self) -> list[Address]:
        """Return all saved addresses."""
        try:
            def _list_all() -> list[Address]:
                with SessionLocal() as db:
                    stmt = select(Address)
                    return list(db.scalars(stmt).all())

            return await asyncio.to_thread(_list_all)
        except SQLAlchemyError:
            logger.exception("Database error while listing addresses.")
            raise
        except Exception:
            logger.exception("Unexpected error while listing addresses.")
            raise

    async def update(self, address_id: int, payload: AddressUpdate) -> Address | None:
        """Apply updates to an existing address and persist changes."""
        try:
            def _update() -> Address | None:
                with SessionLocal() as db:
                    address = db.get(Address, address_id)
                    if address is None:
                        return None
                    for field, value in payload.model_dump(exclude_none=True).items():
                        setattr(address, field, value)
                    db.add(address)
                    db.commit()
                    db.refresh(address)
                    return address

            return await asyncio.to_thread(_update)
        except SQLAlchemyError:
            logger.exception("Database error while updating address id=%s.", address_id)
            raise
        except Exception:
            logger.exception("Unexpected error while updating address id=%s.", address_id)
            raise

    async def delete(self, address_id: int) -> bool:
        """Delete an address record from the database."""
        try:
            def _delete() -> bool:
                with SessionLocal() as db:
                    address = db.get(Address, address_id)
                    if address is None:
                        return False
                    db.delete(address)
                    db.commit()
                    return True

            return await asyncio.to_thread(_delete)
        except SQLAlchemyError:
            logger.exception("Database error while deleting address id=%s.", address_id)
            raise
        except Exception:
            logger.exception("Unexpected error while deleting address id=%s.", address_id)
            raise

