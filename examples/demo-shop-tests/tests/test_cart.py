import unittest

from shop import cart


class CartTests(unittest.TestCase):
    def test_basket_total_adds_prices(self):
        self.assertEqual(cart.total_pence(["MUG-01", "SCF-02"]), 3700)

    def test_empty_basket_is_free(self):
        self.assertEqual(cart.total_pence([]), 0)

    def test_promo_code_takes_ten_percent_off(self):
        self.assertEqual(cart.apply_code("winter10"), 10)
        self.assertEqual(cart.total_pence(["SCF-02"]), 2250)

    def test_unknown_code_is_rejected(self):
        with self.assertRaises(ValueError):
            cart.apply_code("FREESTUFF")


if __name__ == "__main__":
    unittest.main()
