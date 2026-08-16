import unittest
from subsystems.payment import Payment

class TestPayment(unittest.TestCase):
    def setUp(self):
        self.payment = Payment()

    def test_process_success(self):
        self.assertTrue(self.payment.process(100.0, "credit"))

    def test_process_negative_amount(self):
        self.assertFalse(self.payment.process(-10.0, "cash"))