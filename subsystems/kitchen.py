import time
from typing import List


class Kitchen:
    """Simulates food preparation in the kitchen."""

    def cook(self, order_items: List[str]) -> None:
        """Cook each item in the order.

        Simulates cooking by sleeping for 0.5 seconds per item and printing a message.

        Args:
            order_items: A list of item names to cook.
        """
        for item in order_items:
            time.sleep(0.5)
            print(f"Kitchen: Cooking {item}... Done.")