"""Run with python demo/test_booking.py. No persistent database is created."""
import sqlite3
import unittest
from pathlib import Path


class BookingTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript(Path(__file__).with_name("schema.sql").read_text())
        self.book(1, 42, "18:00")
        self.db.commit()

    def book(self, booking, guest, time):
        self.db.execute("INSERT INTO reservation VALUES (?, ?, 7, ?)",
                        (booking, guest, "2026-01-12 " + time))

    def test_valid_join(self):
        row = self.db.execute("""
            SELECT display_name, seats FROM reservation
            JOIN customer USING (customer_id)
            JOIN dining_table USING (table_id)
            WHERE booking_id = 1
        """).fetchone()
        self.assertEqual(row, ("Sample guest", 4))

    def test_missing_customer(self):
        with self.assertRaisesRegex(sqlite3.IntegrityError, "FOREIGN KEY"):
            self.book(2, 99, "19:00")

    def test_duplicate_booking_id(self):
        with self.assertRaisesRegex(sqlite3.IntegrityError, "booking_id"):
            self.book(1, 42, "19:00")

    def test_exact_slot_collision(self):
        with self.assertRaisesRegex(sqlite3.IntegrityError, "table_id"):
            self.book(2, 42, "18:00")

    def test_cancel_edit(self):
        self.db.execute("UPDATE reservation SET starts_at = '2026-01-12 20:00'")
        self.db.rollback()
        self.assertEqual(self.db.execute("SELECT starts_at FROM reservation").fetchone(),
                         ("2026-01-12 18:00",))


if __name__ == "__main__":
    unittest.main(verbosity=2)
