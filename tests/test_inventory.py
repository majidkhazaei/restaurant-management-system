import unittest
from subsystems.inventory import Inventory

class TestInventory(unittest.TestCase):
    def setUp(self):
        self.inventory = Inventory()

    def test_default_stock(self):
        self.assertEqual(self.inventory.get_stock("pizza"), 5)
        self.assertEqual(self.inventory.get_stock("burger"), 3)

    def test_check_stock_success(self):
        self.assertTrue(self.inventory.check_stock("pizza", 3))

    def test_check_stock_insufficient(self):
        self.assertFalse(self.inventory.check_stock("pizza", 10))

    def test_check_stock_invalid_quantity(self):
        self.assertFalse(self.inventory.check_stock("pizza", 0))
        self.assertFalse(self.inventory.check_stock("pizza", -1))

    def test_reduce_stock_success(self):
        self.assertTrue(self.inventory.reduce_stock("pizza", 2))
        self.assertEqual(self.inventory.get_stock("pizza"), 3)

    def test_reduce_stock_insufficient(self):
        self.assertFalse(self.inventory.reduce_stock("pizza", 10))
        self.assertEqual(self.inventory.get_stock("pizza"), 5)
