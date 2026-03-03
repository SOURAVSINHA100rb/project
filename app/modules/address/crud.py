"""CRUD layer for address persistence operations."""

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.address import Address
from app.modules.address.schema import AddressCreate, AddressUpdate


class AddressCrud:
    """Encapsulates all database operations for addresses."""

    def create(self, payload: AddressCreate) -> Address:
        """Create and persist a new address record."""
        with SessionLocal() as db:
            new_address = Address(**payload.model_dump())
            db.add(new_address)
            db.commit()
            db.refresh(new_address)
        return new_address

    def get_by_id(self, address_id: int) -> Address | None:
        """Fetch an address by its primary key."""
        with SessionLocal() as db:
            return db.get(Address, address_id)

    def list_all(self) -> list[Address]:
        """Return all saved addresses."""
        with SessionLocal() as db:
            stmt = select(Address)
            return list(db.scalars(stmt).all())

    def update(self, address_id: int, payload: AddressUpdate) -> Address | None:
        """Apply updates to an existing address and persist changes."""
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

    def delete(self, address_id: int) -> bool:
        """Delete an address record from the database."""
        with SessionLocal() as db:
            address = db.get(Address, address_id)
            if address is None:
                return False
            db.delete(address)
            db.commit()
            return True

