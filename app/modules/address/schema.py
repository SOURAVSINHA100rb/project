"""Pydantic request and response schemas for addresses."""

from pydantic import BaseModel, ConfigDict, Field, model_validator


class AddressBase(BaseModel):
    """Common address attributes shared by write operations."""

    name: str = Field(min_length=1, max_length=120)
    line1: str | None = Field(default=None, max_length=255)
    city: str | None = Field(default=None, max_length=120)
    state: str | None = Field(default=None, max_length=120)
    postal_code: str | None = Field(default=None, max_length=30)
    country: str | None = Field(default=None, max_length=120)
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class AddressCreate(AddressBase):
    """Schema for creating a new address."""


class AddressUpdate(BaseModel):
    """Schema for updating an address."""

    name: str | None = Field(default=None, min_length=1, max_length=120)
    line1: str | None = Field(default=None, max_length=255)
    city: str | None = Field(default=None, max_length=120)
    state: str | None = Field(default=None, max_length=120)
    postal_code: str | None = Field(default=None, max_length=30)
    country: str | None = Field(default=None, max_length=120)
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)

    @model_validator(mode="after")
    def validate_not_empty(self) -> "AddressUpdate":
        """Ensure at least one field is provided during updates."""
        if not any(value is not None for value in self.model_dump().values()):
            raise ValueError("At least one field must be provided for update.")
        return self


class AddressRead(AddressBase):
    """Schema returned when reading a saved address."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class NearbyAddressRead(AddressRead):
    """Schema returned for nearby address lookups."""

    distance_km: float

