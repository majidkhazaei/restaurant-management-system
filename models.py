from typing import TypedDict


class OrderItem(TypedDict):
    """Represents a single order item with name and quantity."""

    item: str
    quantity: int