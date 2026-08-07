import time
from typing import List

class Kitchen:
    def cook(self, order_items: List[str]) -> None:
        for item in order_items:
            time.sleep(0.5)
            print(f"Kitchen: Cooking {item}... Done.")