import unittest
from cart import average_price


class TestAveragePrice(unittest.TestCase):

    def test_empty_cart(self):
        with self.assertRaises(ValueError):
            average_price([])

    def test_multiple_items(self):
        cart = [
            {"price": 100, "qty": 2},
            {"price": 50, "qty": 1}
        ]

        self.assertEqual(average_price(cart), 125)


if __name__ == "__main__":
    unittest.main()
