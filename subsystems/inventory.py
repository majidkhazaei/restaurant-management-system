from typing import Dict


class Inventory:
    """Manages stock of food items in the restaurant.

    Stores current stock and provides methods to check and reduce stock.
    Default stock is defined in DEFAULT_STOCK, but can be customized during initialization.
    """

    DEFAULT_STOCK: Dict[str, int] = {
        "pizza": 5,
        "burger": 3,
        "cola": 10,
        "salad": 4
    }

    def __init__(self, initial_stock: Dict[str, int] | None = None) -> None:
        """Initialize inventory with optional custom stock.

        Args:
            initial_stock: A dictionary of item names to quantities. If None, uses DEFAULT_STOCK.
        """
        self._stock = (initial_stock.copy() if initial_stock is not None
                       else self.DEFAULT_STOCK.copy())

    def check_stock(self, item: str, quantity: int) -> bool:
        """Check if a requested quantity of an item is available.

        Args:
            item: The name of the item.
            quantity: The requested quantity (must be positive).

        Returns:
            True if the item exists and has at least the requested quantity, otherwise False.
        """
        if quantity <= 0:
            return False
        return self._stock.get(item, 0) >= quantity

    def reduce_stock(self, item: str, quantity: int) -> bool:
        """Reduce stock for an item if sufficient quantity is available.

        Args:
            item: The name of the item.
            quantity: The quantity to reduce (must be positive).

        Returns:
            True if stock was successfully reduced, False if insufficient stock or invalid quantity.
        """
        if quantity <= 0:
            return False
        if self.check_stock(item, quantity):
            self._stock[item] -= quantity
            return True
        return False

    def get_stock(self, item: str) -> int:
        """Get the current stock quantity for an item.

        Args:
            item: The name of the item.

        Returns:
            The current stock quantity, or 0 if the item does not exist.
        """
        return self._stock.get(item, 0)

    def __repr__(self) -> str:
        return f"Inventory({self._stock})"