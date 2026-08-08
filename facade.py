from typing import Dict, List, Union

from subsystems.inventory import Inventory
from subsystems.kitchen import Kitchen
from subsystems.notifier import Notifier
from subsystems.payment import Payment


class RestaurantFacade:
    MENU = {
        "pizza": 8.0,
        "burger": 5.0,
        "cola": 1.5,
        "salad": 4.0
    }

    def __init__(self):
        self._inventory = Inventory()
        self._kitchen = Kitchen()
        self._notifier = Notifier()
        self._payment = Payment()

    def place_order(
        self,
        order_items: List[Dict[str, Union[str, int]]],
        payment_method: str,
        customer_phone: str
    ) -> bool:

        if not order_items:
            print("Facade: Error - order_items is empty or None")
            return False

        for order in order_items:
            item = order.get("item")
            quantity = order.get("quantity")
            if item is None or quantity is None:
                print("Facade: Error - invalid order item structure (missing 'item' or 'quantity')")
                return False
            if not isinstance(quantity, int) or quantity <= 0:
                print(f"Facade: Error - invalid quantity '{quantity}' for item '{item}' (must be positive integer)")
                return False
            if item not in self.MENU:
                print(f"Facade: Error - item '{item}' not in menu")
                return False

        for order in order_items:
            item = order["item"]
            quantity = order["quantity"]
            if not self._inventory.check_stock(item, quantity):
                print(f"Facade: Error - insufficient stock for {item}")
                return False

        total = 0.0
        for order in order_items:
            item = order["item"]
            quantity = order["quantity"]
            total += self.MENU[item] * quantity
        print(f"Facade: Total amount = ${total:.2f}")

        for order in order_items:
            item = order["item"]
            quantity = order["quantity"]
            if not self._inventory.reduce_stock(item, quantity):
                print(f"Facade: Error - unexpected failure reducing stock for {item}")
                return False

        if not self._payment.process(total, payment_method):
            print("Facade: Error - payment failed")
            return False

        items_for_cooking = list({order["item"] for order in order_items})
        self._kitchen.cook(items_for_cooking)

        order_description = ", ".join(
            f"{order['item']} x{order['quantity']}" for order in order_items
        )
        message = f"Your order ({order_description}) is being prepared."
        self._notifier.send(message, customer_phone)

        print(f"Facade: Order placed successfully for {customer_phone}")
        return True