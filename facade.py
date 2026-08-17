from typing import Dict, List, Any, Optional

from subsystems.inventory import Inventory
from event_manager import EventManager
from subsystems.kitchen import Kitchen
from subsystems.notifier import Notifier
from subsystems.payment import Payment
from subsystems.reservation import Reservation
from logger import logger
from models import OrderItem
from exceptions import (
    InvalidOrderError, ItemNotOnMenuError,
    InsufficientStockError, PaymentFailedError, RestaurantError, ReservationError
)


class RestaurantFacade:
    """Facade for the restaurant system providing a simplified interface.

    Coordinates all subsystems (inventory, payment, kitchen, notification, reservation)
    to handle order placement and table reservation. Uses an EventManager to publish
    events (order_placed, table_reserved) for notifications and logging.

    Attributes:
        MENU: Dictionary mapping item names to their prices.
    """

    MENU = {
        "pizza": 8.0,
        "burger": 5.0,
        "cola": 1.5,
        "salad": 4.0
    }

    def __init__(
        self,
        inventory: Optional[Inventory] = None,
        kitchen: Optional[Kitchen] = None,
        notifier: Optional[Notifier] = None,
        payment: Optional[Payment] = None,
        reservation: Optional[Reservation] = None,
        event_manager: Optional[EventManager] = None
    ):
        """Initialize the facade with optional dependency injection.

        Args:
            inventory: Custom Inventory instance (default: new Inventory).
            kitchen: Custom Kitchen instance (default: new Kitchen).
            notifier: Custom Notifier instance (default: new Notifier).
            payment: Custom Payment instance (default: new Payment).
            reservation: Custom Reservation instance (default: new Reservation).
            event_manager: Custom EventManager instance (default: new EventManager).
        """
        self._inventory = inventory or Inventory()
        self._kitchen = kitchen or Kitchen()
        self._notifier = notifier or Notifier()
        self._payment = payment or Payment()
        self._reservation = reservation or Reservation()
        self._event_manager = event_manager or EventManager()

        # Register observers for order and reservation events
        self._event_manager.subscribe("order_placed", self._send_order_notification)
        self._event_manager.subscribe("order_placed", self._log_order_event)
        self._event_manager.subscribe("table_reserved", self._send_reservation_notification)
        self._event_manager.subscribe("table_reserved", self._log_reservation_event)

    def _send_order_notification(self, data: Dict[str, Any]) -> None:
        """Observer callback for sending order confirmation SMS."""
        self._notifier.send(data["message"], data["recipient"])

    def _log_order_event(self, data: Dict[str, Any]) -> None:
        """Observer callback for logging order events."""
        logger.info(f"Order event: {data['details']}")

    def _send_reservation_notification(self, data: Dict[str, Any]) -> None:
        """Observer callback for sending reservation confirmation SMS."""
        recipient = data.get("recipient")
        if recipient:
            self._notifier.send(data["message"], data["recipient"])

    def _log_reservation_event(self, data: Dict[str, Any]) -> None:
        """Observer callback for logging reservation events."""
        logger.info(f"Reservation event: {data['details']}")

    def place_order(
        self,
        order_items: List[OrderItem],
        payment_method: str,
        customer_phone: str
    ) -> bool:
        """Place a new order.

        Validates input, checks stock, calculates total, reduces stock,
        processes payment, sends order to kitchen, and notifies customer.

        Args:
            order_items: List of order items (each with 'item' and 'quantity').
            payment_method: Payment method (e.g., "credit", "cash", "wallet").
            customer_phone: Customer's phone number for notifications.

        Returns:
            True if order was placed successfully.

        Raises:
            InvalidOrderError: If order is empty, has missing keys, or invalid quantity.
            ItemNotOnMenuError: If an item is not on the menu.
            InsufficientStockError: If stock for any item is insufficient.
            PaymentFailedError: If payment processing fails.
            RestaurantError: For unexpected stock reduction failures.
        """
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

        items_for_cooking = list({order["item"] for order in order_items})
        self._kitchen.cook(items_for_cooking)

        order_description = ", ".join(
            f"{order['item']} x{order['quantity']}" for order in order_items
        )
        message = f"Your order ({order_description}) is being prepared."

        self._event_manager.notify("order_placed", {
            "message": message,
            "recipient": customer_phone,
            "details": f"Order placed for {customer_phone} with items {order_description}"
        })
        return True

    def reserve_table(
        self,
        table_number: int,
        datetime: str,
        customer_name: str,
        customer_phone: str = ""
    ) -> bool:
        """Reserve a table for a specific time.

        Checks availability, creates a reservation, and sends notification.

        Args:
            table_number: Table number to reserve.
            datetime: Date and time string (format: "YYYY-MM-DD HH:MM").
            customer_name: Name of the customer.
            customer_phone: Optional phone number for notification (if provided).

        Returns:
            True if reservation was successful.

        Raises:
            ReservationError: If the table is already booked or an unexpected error occurs.
        """
        if not self._reservation.is_available(table_number, datetime):
            raise ReservationError(table_number, datetime, "Table is already reserved.")

        if not self._reservation.reserve(table_number, datetime, customer_name):
            raise ReservationError(table_number, datetime, "Unexpected error during reservation.")

        self._event_manager.notify("table_reserved", {
            "message": f"Your table {table_number} is reserved for {datetime}.",
            "recipient": customer_phone,
            "details": f"Table {table_number} reserved for {customer_name} at {datetime}"
        })

        return True