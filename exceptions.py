class RestaurantError(Exception):
    pass


class InvalidOrderError(RestaurantError):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class ItemNotOnMenuError(RestaurantError):
    def __init__(self, item: str):
        self.item = item
        self.message = f"Item '{item}' is not on the menu."
        super().__init__(self.message)


class InsufficientStockError(RestaurantError):
    def __init__(self, item: str, requested: int, available: int):
        self.item = item
        self.requested = requested
        self.available = available
        self.message = f"Insufficient stock for '{item}'. Requested: {requested}, Available: {available}"
        super().__init__(self.message)


class PaymentFailedError(RestaurantError):
    def __init__(self, amount: float, method: str):
        self.amount = amount
        self.method = method
        self.message = f"Payment of ${amount} via {method} failed."
        super().__init__(self.message)


class ReservationError(RestaurantError):
    def __init__(self, table_number: int, datetime: str, reason: str = ""):
        self.table_number = table_number
        self.datetime = datetime
        self.message = f"Reservation failed for table {table_number} at {datetime}. {reason}"
        super().__init__(self.message)