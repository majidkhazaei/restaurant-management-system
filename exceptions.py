"""Custom exceptions for the restaurant system."""


class RestaurantError(Exception):
    """Base exception for all restaurant-specific errors."""

    pass


class InvalidOrderError(RestaurantError):
    """Raised when an order structure is invalid (empty, missing keys, or invalid quantity)."""

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class ItemNotOnMenuError(RestaurantError):
    """Raised when an ordered item does not exist in the menu."""

    def __init__(self, item: str):
        self.item = item
        self.message = f"Item '{item}' is not on the menu."
        super().__init__(self.message)


class InsufficientStockError(RestaurantError):
    """Raised when stock for an item is insufficient for the requested quantity."""

    def __init__(self, item: str, requested: int, available: int):
        self.item = item
        self.requested = requested
        self.available = available
        self.message = f"Insufficient stock for '{item}'. Requested: {requested}, Available: {available}"
        super().__init__(self.message)


class PaymentFailedError(RestaurantError):
    """Raised when a payment transaction fails."""

    def __init__(self, amount: float, method: str):
        self.amount = amount
        self.method = method
        self.message = f"Payment of ${amount} via {method} failed."
        super().__init__(self.message)


class ReservationError(RestaurantError):
    """Raised when a table reservation fails (e.g., table already booked)."""

    def __init__(self, table_number: int, datetime: str, reason: str = ""):
        self.table_number = table_number
        self.datetime = datetime
        self.message = f"Reservation failed for table {table_number} at {datetime}. {reason}"
        super().__init__(self.message)