from typing import Dict

class Inventory:
    DEFAULT_STOCK: Dict[str, int] = {
        "pizza": 5,
        "burger": 3,
        "cola": 10,
        "salad": 4
    }

    def __init__(self, initial_stock: Dict[str, int] | None = None) -> None:
        self._stock = (initial_stock.copy() if initial_stock is not None 
                       else self.DEFAULT_STOCK.copy())

    def check_stock(self, item: str, quantity: int) -> bool:
        if quantity <= 0:
            return False
        return self._stock.get(item, 0) >= quantity

    def reduce_stock(self, item: str, quantity: int) -> bool:
        if quantity <= 0:
            return False
        if self.check_stock(item, quantity):
            self._stock[item] -= quantity
            return True
        return False

    def __repr__(self) -> str:
        return f"Inventory({self._stock})"

    def get_stock(self, item: str) -> int:
        return self._stock.get(item, 0)