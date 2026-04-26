import tempfile
import unittest
from datetime import date
from pathlib import Path

from hotel_system.models import DoubleRoom, Guest, SingleRoom, SuiteRoom
from hotel_system.storage import JsonStorage
from hotel_system.system import Hotel


class TestHotelSystem(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.filepath = Path(self.temp_dir.name) / "hotel_test.json"
        self.storage = JsonStorage(str(self.filepath))
        self.hotel = Hotel("Test Hotel", self.storage)

        self.hotel.add_room(SingleRoom("101", 50.0))
        self.hotel.add_room(DoubleRoom("202", 100.0))
        self.hotel.add_room(SuiteRoom("303", 200.0))
        self.hotel.add_guest(Guest("G001", "Test User", "user@example.com"))

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_make_reservation(self) -> None:
        reservation = self.hotel.make_reservation(
            "R001", "101", "G001", date(2026, 5, 1), date(2026, 5, 3)
        )
        self.assertEqual(reservation.nights(), 2)
        self.assertTrue(self.hotel.rooms["101"].is_reserved)

    def test_cancel_reservation(self) -> None:
        self.hotel.make_reservation("R001", "101", "G001", date(2026, 5, 1), date(2026, 5, 3))
        self.hotel.cancel_reservation("R001")
        self.assertFalse(self.hotel.rooms["101"].is_reserved)
        self.assertFalse(self.hotel.guests["G001"].reservation_ids)

    def test_polymorphic_price_calculation(self) -> None:
        self.hotel.make_reservation("R001", "202", "G001", date(2026, 5, 1), date(2026, 5, 5))
        total = self.hotel.calculate_bill("R001")
        self.assertEqual(total, 380.0)

    def test_suite_has_service_fee(self) -> None:
        self.hotel.make_reservation("R002", "303", "G001", date(2026, 5, 1), date(2026, 5, 2))
        total = self.hotel.calculate_bill("R002")
        self.assertEqual(total, 240.0)

    def test_save_and_load(self) -> None:
        self.hotel.make_reservation("R001", "101", "G001", date(2026, 5, 1), date(2026, 5, 3))
        self.hotel.save_to_file()

        new_hotel = Hotel("Loaded", self.storage)
        new_hotel.load_from_file()

        self.assertIn("101", new_hotel.rooms)
        self.assertIn("G001", new_hotel.guests)
        self.assertIn("R001", new_hotel.reservations)
        self.assertTrue(new_hotel.rooms["101"].is_reserved)


if __name__ == "__main__":
    unittest.main()
