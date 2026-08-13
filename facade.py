from typing import Dict, List, Union

from subsystems.inventory import Inventory
from subsystems.kitchen import Kitchen
from subsystems.notifier import Notifier
from subsystems.payment import Payment
from subsystems.reservation import Reservation
from logger import logger
from exceptions import (
    InvalidOrderError, ItemNotOnMenuError,
    InsufficientStockError, PaymentFailedError,RestaurantError,ReservationError
)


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
        self._reservation = Reservation()

    def place_order(
        self,
        order_items: List[Dict[str, Union[str, int]]],
        payment_method: str,
        customer_phone: str
    ) -> bool:
        logger.info(f"Placing order for {customer_phone} with items: {order_items}")

        if not order_items:
            raise InvalidOrderError("Order items cannot be empty or None.")

        for order in order_items:
            item = order.get("item")
            quantity = order.get("quantity")
            if item is None or quantity is None:
                raise InvalidOrderError("Each order item must have 'item' and 'quantity' keys.")
            if not isinstance(quantity, int) or quantity <= 0:
                raise InvalidOrderError("Order quantity must be a positive integer.")
            if item not in self.MENU:
                raise ItemNotOnMenuError(item)

        for order in order_items:
            item = order["item"]
            quantity = order["quantity"]
            if not self._inventory.check_stock(item, quantity):
                available = self._inventory.get_stock(item)
                raise InsufficientStockError(item, quantity, available)

        total = 0.0
        for order in order_items:
            item = order["item"]
            quantity = order["quantity"]
            total += self.MENU[item] * quantity
        logger.debug(f"Facade: Total amount = ${total:.2f}")

        for order in order_items:
            item = order["item"]
            quantity = order["quantity"]
            if not self._inventory.reduce_stock(item, quantity):
                raise RestaurantError(f"Unexpected failure reducing stock for '{item}'.")

        if not self._payment.process(total, payment_method):
            raise PaymentFailedError(total, payment_method)

        logger.info("Payment processed successfully.")

        items_for_cooking = list({order["item"] for order in order_items})
        self._kitchen.cook(items_for_cooking)

        order_description = ", ".join(
            f"{order['item']} x{order['quantity']}" for order in order_items
        )
        message = f"Your order ({order_description}) is being prepared."
        self._notifier.send(message, customer_phone)

        logger.info(f"Facade: Order placed successfully for {customer_phone}")
        return True

    def reserve_table(
            self,
            table_number: int,
            datetime: str,
            customer_name: str,
            customer_phone: str = ""  
    ) -> bool:
        logger.info(f"Reserving table {table_number} for {customer_name} at {datetime}")

        if not self._reservation.is_available(table_number, datetime):
            raise ReservationError(table_number, datetime, "Table is already reserved.")

        if not self._reservation.reserve(table_number, datetime, customer_name):
            raise ReservationError(table_number, datetime, "Unexpected error during reservation.")

        if customer_phone:
            message = f"Your table {table_number} is reserved for {datetime}."
            self._notifier.send(message, customer_phone)

        logger.info(f"Table {table_number} reserved successfully for {customer_name}")
        return True