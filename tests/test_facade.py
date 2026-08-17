import unittest
from unittest.mock import Mock, patch
from facade import RestaurantFacade
from exceptions import (
    InvalidOrderError, ItemNotOnMenuError,
    InsufficientStockError, PaymentFailedError, ReservationError
)


class TestFacade(unittest.TestCase):
    def setUp(self):
        RestaurantFacade._instance = None

        self.mock_inventory = Mock()
        self.mock_payment = Mock()
        self.mock_kitchen = Mock()
        self.mock_notifier = Mock()
        self.mock_reservation = Mock()
        self.mock_event_manager = Mock()

        self.facade = RestaurantFacade(
            inventory=self.mock_inventory,
            payment=self.mock_payment,
            kitchen=self.mock_kitchen,
            notifier=self.mock_notifier,
            reservation=self.mock_reservation,
            event_manager=self.mock_event_manager
        )

    def tearDown(self):
        RestaurantFacade._instance = None

    def test_place_order_success(self):
        self.mock_inventory.check_stock.return_value = True
        self.mock_inventory.reduce_stock.return_value = True
        self.mock_payment.process.return_value = True

        order = [{"item": "pizza", "quantity": 2}]
        result = self.facade.place_order(order, "credit", "+123")

        self.assertTrue(result)
        self.mock_inventory.check_stock.assert_called_with("pizza", 2)
        self.mock_inventory.reduce_stock.assert_called_with("pizza", 2)
        self.mock_payment.process.assert_called_with(16.0, "credit")
        self.mock_kitchen.cook.assert_called_with(["pizza"])
        self.mock_event_manager.notify.assert_called_once()

    def test_place_order_insufficient_stock(self):
        self.mock_inventory.check_stock.return_value = False
        self.mock_inventory.get_stock.return_value = 1

        order = [{"item": "pizza", "quantity": 2}]
        with self.assertRaises(InsufficientStockError):
            self.facade.place_order(order, "credit", "+123")

        self.mock_inventory.reduce_stock.assert_not_called()

    def test_place_order_item_not_on_menu(self):
        order = [{"item": "sushi", "quantity": 1}]
        with self.assertRaises(ItemNotOnMenuError):
            self.facade.place_order(order, "credit", "+123")

    def test_place_order_invalid_structure(self):
        order = [{"item": "pizza"}]  # بدون quantity
        with self.assertRaises(InvalidOrderError):
            self.facade.place_order(order, "credit", "+123")

    def test_place_order_payment_failed(self):
        self.mock_inventory.check_stock.return_value = True
        self.mock_inventory.reduce_stock.return_value = True
        self.mock_payment.process.return_value = False

        order = [{"item": "pizza", "quantity": 1}]
        with self.assertRaises(PaymentFailedError):
            self.facade.place_order(order, "credit", "+123")

    def test_reserve_table_success(self):
        self.mock_reservation.is_available.return_value = True
        self.mock_reservation.reserve.return_value = True

        result = self.facade.reserve_table(
            5,
            "2025-01-20 19:00",
            "Ali",
            "+123"
        )
        self.assertTrue(result)
        self.mock_event_manager.notify.assert_called_once()

    def test_reserve_table_not_available(self):
        self.mock_reservation.is_available.return_value = False

        with self.assertRaises(ReservationError):
            self.facade.reserve_table(
                5,
                "2025-01-20 19:00",
                "Ali",
                "+123"
            )

    def test_singleton(self):
        """Ensure that RestaurantFacade is a singleton."""
        facade1 = RestaurantFacade()
        facade2 = RestaurantFacade()
        self.assertIs(facade1, facade2)