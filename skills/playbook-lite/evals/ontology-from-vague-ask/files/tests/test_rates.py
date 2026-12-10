import unittest

from shipcalc.rates import shipping_cost


class ShippingCostTests(unittest.TestCase):
    def test_small_order_is_charged(self):
        self.assertEqual(shipping_cost(20.00, "A", 1.0), 5.20)

    def test_large_order_ships_free(self):
        self.assertEqual(shipping_cost(60.00, "C", 3.0), 0.0)

    def test_heavy_parcel_surcharge(self):
        self.assertEqual(shipping_cost(10.00, "B", 25.0), 44.00)

    def test_unknown_zone(self):
        with self.assertRaises(ValueError):
            shipping_cost(10.00, "Z", 1.0)

    def test_negative_subtotal(self):
        with self.assertRaises(ValueError):
            shipping_cost(-1.00, "A", 1.0)


if __name__ == "__main__":
    unittest.main()
