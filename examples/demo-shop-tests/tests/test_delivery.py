import unittest
from datetime import date, timedelta

from shop import delivery


class DeliveryTests(unittest.TestCase):
    def test_standard_delivery_takes_three_days(self):
        self.assertEqual(delivery.arrival_date(), date.today() + timedelta(days=3))

    def test_express_is_sooner(self):
        self.assertLess(delivery.arrival_date(express=True), delivery.arrival_date())

    def test_text_names_the_day(self):
        self.assertTrue(delivery.arrives_by_text().startswith("Arrives by "))

    def test_late_after_expected_day(self):
        expected = date(2026, 12, 1)
        self.assertTrue(delivery.is_late(expected, today=date(2026, 12, 2)))
        self.assertFalse(delivery.is_late(expected, today=date(2026, 12, 1)))


if __name__ == "__main__":
    unittest.main()
