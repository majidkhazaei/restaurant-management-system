import unittest
from subsystems.reservation import Reservation

class TestReservation(unittest.TestCase):
    def setUp(self):
        self.reservation = Reservation()

    def test_reserve_success(self):
        self.assertTrue(self.reservation.reserve(1, "2025-01-20 19:00", "Ali"))
        self.assertFalse(self.reservation.is_available(1, "2025-01-20 19:00"))

    def test_reserve_duplicate(self):
        self.reservation.reserve(1, "2025-01-20 19:00", "Ali")
        self.assertFalse(self.reservation.reserve(1, "2025-01-20 19:00", "Sara"))

    def test_is_available(self):
        self.assertTrue(self.reservation.is_available(2, "2025-01-21 20:00"))
        self.reservation.reserve(2, "2025-01-21 20:00", "Mohammad")
        self.assertFalse(self.reservation.is_available(2, "2025-01-21 20:00"))