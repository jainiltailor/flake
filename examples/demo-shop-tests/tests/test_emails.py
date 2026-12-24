import time
import unittest

from shop import emails


class EmailTests(unittest.TestCase):
    def test_confirmation_is_sent(self):
        emails.send_confirmation("A1001")
        time.sleep(0.05)
        self.assertIn("A1001", [order_id for order_id, _ in emails.outbox])

    def test_send_returns_quickly(self):
        start = time.perf_counter()
        emails.send_confirmation("A1002")
        self.assertLess(time.perf_counter() - start, 0.01)


if __name__ == "__main__":
    unittest.main()
