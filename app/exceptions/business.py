"""Business-logic exceptions used by service classes."""


class BusinessLogicException(Exception):
    """Base exception for domain and application business rules."""

    def __init__(self, message: str, status_code: int = 400, error_code: str = "business_error"):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(message)


class AddressNotFoundException(BusinessLogicException):
    """Raised when an address record cannot be found."""

    def __init__(self, address_id: int):
        super().__init__(
            message=f"Address with id={address_id} was not found.",
            status_code=404,
            error_code="address_not_found",
        )

