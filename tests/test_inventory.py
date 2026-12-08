import unittest

from inventory import multiply, remove, restock_needed


class InventoryTest(unittest.TestCase):
    def test_restock_strictly_below(self):
        self.assertEqual(restock_needed({"a": 1, "b": 5, "c": 4}, 5), ["a", "c"])

    def test_remove_ok(self):
        self.assertEqual(remove({"a": 3}, "a", 2), {"a": 1})

    def test_remove_too_many(self):
        with self.assertRaises(ValueError):
            remove({"a": 1}, "a", 2)

    def test_remove_non_positive(self):
        with self.assertRaises(ValueError):
            remove({"a": 1}, "a", 0)

    def test_multiply_positive(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 5), 0)

    def test_multiply_negative(self):
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(-2, -3), 6)

    def test_multiply_commutative(self):
        self.assertEqual(multiply(7, 9), multiply(9, 7))

    def test_multiply_floats(self):
        self.assertAlmostEqual(multiply(1.5, 2), 3.0)


if __name__ == "__main__":
    unittest.main()
