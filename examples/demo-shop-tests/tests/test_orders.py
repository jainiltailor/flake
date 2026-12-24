import unittest

from shop import orders


class OrderTests(unittest.TestCase):
    def test_order_id_format(self):
        order_id = orders.new_order_id()
        self.assertTrue(order_id.startswith("A"))
        self.assertEqual(len(order_id), 5)

    def test_each_order_gets_its_own_id(self):
        ids = [orders.place_order(["MUG-01"]) for _ in range(30)]
        self.assertEqual(len(set(ids)), 30)


if __name__ == "__main__":
    unittest.main()
