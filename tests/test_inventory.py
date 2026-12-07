import unittest

from inventory import remove, restock_needed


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


if __name__ == "__main__":
    unittest.main()
